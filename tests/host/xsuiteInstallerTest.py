# SPDX-License-Identifier: MIT
# Copyright (c) 2026 The RadioFoundry Authors
# Copyright (c) 2026 MKME Media
"""Installer preflight/backup/identity/codec tests. Hardware services are deterministic stand-ins."""
import argparse
import hashlib
import importlib.util
import json
import pathlib
import types
import unittest
from unittest.mock import patch
import zlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('xsuite_installer', ROOT / 'tools/xsuite/installer.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=pathlib.Path, required=True)
args = parser.parse_args()
OUT = args.output
if OUT.exists() and any(OUT.iterdir()):
    raise SystemExit('Use a new or verified empty task-owned test output directory')
OUT.mkdir(parents=True, exist_ok=True)
BACKUP = OUT / 'backup'
BACKUP.mkdir()
RELEASE = OUT / 'release'
RELEASE.mkdir()
IMAGE = RELEASE / 'xsuite-dm32uv.bin'
IMAGE.write_bytes(b'validated fixture application')
MANIFEST = dict(board='dm32', variant='xsuite', image=IMAGE.name, sha256=hashlib.sha256(IMAGE.read_bytes()).hexdigest())
(RELEASE / 'xsuite-dm32uv.json').write_text(json.dumps(MANIFEST))
FILES = {}
for name, size in [('program-memory.bin', 0x100000), ('data-memory.bin', 0x1000000)]:
    value = bytes(size)
    (BACKUP / name).write_bytes(value)
    FILES[name] = dict(bytes=size, sha256=hashlib.sha256(value).hexdigest())
META = dict(format='xsuite-radio-backup/1', board='dm32', complete=True, files=FILES, source={'board': 'dm32'})


class Board:
    rom_base = 0
    app_base = 0
    codec_slot = (0, 16)
    def options_for_name(self, name): return {} if name == 'dm32' else None
    def codec_present(self, value): return value == 'verified-own-codec'


class Radio:
    def __init__(self): self.writes = 0; self.reset = 0; self.mismatch = False
    def check_id(self, memory): pass
    def sums(self, memory, start, count):
        value = zlib.crc32(bytes(4096)) & 0xffffffff
        return [(value ^ (1 if self.mismatch else 0), 0)] * count
    def write_image(self, image, progress=None): self.writes += 1; return 1, 2
    def reset_chip(self): self.reset += 1


class Tests(unittest.TestCase):
    def setUp(self):
        (BACKUP / 'backup.json').write_text(json.dumps(META))
        self.radio = Radio()
        self.sf = types.SimpleNamespace(
            tool=lambda name: types.SimpleNamespace(parse_slot=lambda value: None) if name == 'hrc7000_codec' else types.SimpleNamespace(check_image=lambda *a: None, MODELS={'dm32': {}}),
            slot_from_file=lambda *a: (b'own codec', 'verified'), contiguous=lambda board, image, slot: image + slot,
            wait_for_rfoundry=lambda port: dict(board='dm32', codec='verified-own-codec'), probe=lambda port: {'board': 'dm32'})
        self.monitor = unittest.mock.Mock(return_value=(self.radio, types.SimpleNamespace(close=lambda: None), {'board': 'dm32'}))
        self.patches = [patch.object(installer, 'RESOURCE_ROOT', OUT), patch.object(installer, '_libraries', return_value=(Board(), self.sf)),
                        patch.object(installer, '_monitor', self.monitor), patch.object(installer, '_initialize_epoch')]
        for p in self.patches: p.start()
    def tearDown(self):
        for p in reversed(self.patches): p.stop()
    def install(self): return installer.install('SIMULATED-NO-COM', IMAGE, BACKUP)
    def test_update_installs_only_after_backup_codec_and_identity_checks(self):
        result = self.install()
        self.assertTrue(result['installed']); self.assertEqual(self.radio.writes, 1); self.assertEqual(self.radio.reset, 1)
    def test_wrong_image_refused_before_open(self):
        with patch.object(installer, 'firmware_info', return_value={**MANIFEST, 'sha256': 'invalid'}):
            with self.assertRaises(RuntimeError): self.install()
        self.monitor.assert_not_called(); self.assertEqual(self.radio.writes, 0)
    def test_corrupt_or_wrong_model_backup_refused_before_open(self):
        for changes in [dict(board='other'), dict(complete=False), dict(files={})]:
            (BACKUP / 'backup.json').write_text(json.dumps({**META, **changes}))
            with self.assertRaises(RuntimeError): self.install()
        self.monitor.assert_not_called(); self.assertEqual(self.radio.writes, 0)
    def test_unverified_own_codec_refused_before_open(self):
        self.sf.slot_from_file = unittest.mock.Mock(side_effect=RuntimeError('unverified codec'))
        with self.assertRaises(RuntimeError): self.install()
        self.monitor.assert_not_called(); self.assertEqual(self.radio.writes, 0)
    def test_different_connected_radio_refused_before_erase(self):
        self.radio.mismatch = True
        with self.assertRaisesRegex(RuntimeError, 'does not match'): self.install()
        self.assertEqual(self.radio.writes, 0); self.assertEqual(self.radio.reset, 0)
    def test_initial_stock_requires_source_bound_channel_conversion(self):
        (BACKUP / 'backup.json').write_text(json.dumps({**META, 'source': {'mode': 'boot-rom'}}))
        with self.assertRaises((FileNotFoundError, RuntimeError)): self.install()
        self.monitor.assert_not_called(); self.assertEqual(self.radio.writes, 0)
    def test_initial_stock_invalid_conversion_refused_before_open(self):
        (BACKUP / 'backup.json').write_text(json.dumps({**META, 'source': {'mode': 'boot-rom'}}))
        (BACKUP / 'converted-codeplug.bin').write_bytes(b'invalid')
        (BACKUP / 'converted-codeplug.json').write_text(json.dumps(dict(sourceSha256=FILES['data-memory.bin']['sha256'], sha256='invalid', bytes=7)))
        with self.assertRaises(RuntimeError): self.install()
        self.monitor.assert_not_called(); self.assertEqual(self.radio.writes, 0)

    def test_existing_radiofoundry_backed_up_from_ram_monitor_preserves_native_channels(self):
        original = (BACKUP / 'program-memory.bin').read_bytes()
        program = bytearray(original)
        program[128:128 + len(b'RadioFoundry\0DM-32UV\0')] = b'RadioFoundry\0DM-32UV\0'
        (BACKUP / 'program-memory.bin').write_bytes(program)
        files = {**FILES, 'program-memory.bin': {'bytes': len(program), 'sha256': hashlib.sha256(program).hexdigest()}}
        (BACKUP / 'backup.json').write_text(json.dumps({**META, 'files': files, 'source': {'mode': 'boot-rom'}}))
        original_tool = self.sf.tool
        def tool(name):
            if name == 'hrc7000_codec': return types.SimpleNamespace(parse_slot=lambda value: {'length': 16})
            if name == 'stubtool': return types.SimpleNamespace(image_board_check=lambda image, board: None if b'DM-32UV\0' in image else 'wrong board')
            return original_tool(name)
        self.sf.tool = tool
        board = Board(); board.codec_slot = (0xE8000, 0x100000)
        try:
            with patch.object(installer, '_libraries', return_value=(board, self.sf)), patch.object(installer, '_write_codeplug') as conversion:
                metadata, _ = installer._verified_backup(BACKUP)
                self.assertEqual(metadata['source']['mode'], 'radiofoundry')
                self.assertEqual(metadata['source']['detectedBy'], 'verified-native-codec-slot')
                self.assertTrue(self.install()['installed'])
                conversion.assert_not_called()
                self.assertEqual(self.radio.writes, 1)
        finally:
            (BACKUP / 'program-memory.bin').write_bytes(original)

    def test_native_slot_without_matching_application_is_not_radiofoundry(self):
        board = Board(); board.codec_slot = (0xE8000, 0x100000)
        codec = types.SimpleNamespace(parse_slot=lambda value: {'length': 16})
        sf = types.SimpleNamespace(tool=lambda name: codec if name == 'hrc7000_codec' else types.SimpleNamespace(image_board_check=lambda image, board: None if b'DM-32UV\0' in image else 'wrong board'))
        for application in (b'stock firmware', b'RadioFoundry\0DM-1801 Pro\0'):
            program = application.ljust(0x100000, b'\0')
            self.assertEqual(installer._backup_source(None, program, board, sf)['mode'], 'boot-rom')

    def test_invalid_native_codec_slot_does_not_skip_stock_channel_conversion(self):
        (BACKUP / 'backup.json').write_text(json.dumps({**META, 'source': {'mode': 'boot-rom'}}))
        self.assertEqual(installer._verified_backup(BACKUP)[0]['source']['mode'], 'boot-rom')
        with self.assertRaises((FileNotFoundError, RuntimeError)):
            self.install()
        self.monitor.assert_not_called()
    def test_manifest_path_escape_and_hash_refused(self):
        for altered in [dict(image='../backup/program-memory.bin'), dict(sha256='invalid'), dict(board='other')]:
            (RELEASE / 'xsuite-dm32uv.json').write_text(json.dumps({**MANIFEST, **altered}))
            with self.assertRaises(RuntimeError): installer.firmware_info(OUT)
        (RELEASE / 'xsuite-dm32uv.json').write_text(json.dumps(MANIFEST))
    def test_restore_preserves_calibration_and_verifies_same_radio(self):
        result = installer.restore('SIMULATED-NO-COM', BACKUP)
        self.assertTrue(result['restoredApplication']); self.assertEqual(self.radio.writes, 1)

    def recovery_directory(self):
        directory = OUT / self.id().split('.')[-1]
        directory.mkdir()
        for name in FILES:
            (directory / name).write_bytes((BACKUP / name).read_bytes())
        return directory

    def test_recover_requires_all_sectors_and_preserves_raw_files(self):
        directory = self.recovery_directory()
        events = []
        before = {name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in FILES}
        result = installer.recover_backup('SIMULATED-NO-COM', directory, events.append)
        self.assertTrue(result['complete'])
        self.assertEqual(before, {name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in FILES})
        self.assertTrue((directory / 'backup.json').is_file())
        self.assertEqual({event.get('file') for event in events if event.get('file')}, set(FILES))
        self.assertEqual(self.radio.writes, 0)

    def test_recover_mismatch_remains_incomplete_and_can_retry(self):
        directory = self.recovery_directory()
        self.radio.mismatch = True
        with self.assertRaisesRegex(RuntimeError, 'does not match'):
            installer.recover_backup('SIMULATED-NO-COM', directory)
        self.assertFalse((directory / 'backup.json').exists())
        self.radio.mismatch = False
        self.assertTrue(installer.recover_backup('SIMULATED-NO-COM', directory)['complete'])
        self.assertEqual(self.radio.writes, 0)

    def test_recover_cancellation_preserves_raw_files_and_can_retry(self):
        directory = self.recovery_directory()
        def cancelled(event):
            if event.get('done', 0) > 0:
                raise RuntimeError('Cancelled by operator')
        with self.assertRaisesRegex(RuntimeError, 'Cancelled'):
            installer.recover_backup('SIMULATED-NO-COM', directory, cancelled)
        self.assertFalse((directory / 'backup.json').exists())
        self.assertEqual({name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in FILES},
                         {name: value['sha256'] for name, value in FILES.items()})
        self.assertTrue(installer.recover_backup('SIMULATED-NO-COM', directory)['complete'])

    def test_recover_missing_memory_refused_before_open(self):
        directory = OUT / self.id().split('.')[-1]
        directory.mkdir()
        with self.assertRaisesRegex(RuntimeError, 'Back up radio'):
            installer.recover_backup('SIMULATED-NO-COM', directory)
        self.monitor.assert_not_called()

    def test_checked_port_cancels_wait_and_forwards_settings(self):
        port = types.SimpleNamespace(timeout=0.1, baudrate=115200, read=unittest.mock.Mock(), write=unittest.mock.Mock())
        callback = unittest.mock.Mock(side_effect=RuntimeError('Cancelled by operator'))
        checked = installer._CheckedPort(port, callback)
        checked.timeout = 0.02
        self.assertEqual(port.timeout, 0.02)
        with self.assertRaisesRegex(RuntimeError, 'Cancelled'):
            checked.read(1)
        port.read.assert_not_called()
        with self.assertRaisesRegex(RuntimeError, 'Cancelled'):
            checked.write(b'x')
        port.write.assert_not_called()


if __name__ == '__main__':
    unittest.main(argv=['xsuiteInstallerTest'], verbosity=2)
