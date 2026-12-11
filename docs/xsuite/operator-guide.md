<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (c) 2026 The RadioFoundry Authors -->
<!-- Copyright (c) 2026 MKME Media -->

# DM-32UV X Suite Radio operator guide

Program a DM-32UV, maintain its channels and contacts offline, and use it to send positions, check-ins, assistance reports and short field messages to XTOC or XCOM. The receiving application matches the callsign or DMR ID already carried by the radio transmission to a saved person in Team. The person's team and squad come from that roster entry.

Keep this guide with the installed application. Open **Radios → DM32 Programming** in XTOC or XCOM for the programming-cable connection, firmware tools and bundled **Codeplug Editor**. The **Radio guide** opens this local copy. Both HTML and printable PDF include the programming and operating steps.

## Program your radio from start to finish

1. Connect the programming/data cable, switch on the radio and open **Radios → DM32 Programming**. Choose **Find radios**, select the radio and read its connection status.
2. For firmware installation, complete **Install, update and recover the radio** below: save the original radio backup, select its verified copy and install the bundled X Suite Radio firmware.
3. Scroll to **Offline codeplug editor** in the same tab and choose **Read from Radio**, or use **Open File** to continue from a saved codeplug.
4. Set the radio identity, edit channels, arrange zones and contacts, and review **Problems**. Save a **Codeplug File (.bin)** as the working copy.
5. Choose **Write to Radio**, review the change summary and wait for the verified completion result. Keep the saved original backup and the codeplug files with the radio.
6. Choose **Connect radio** for the agreed APRS or DMR path. Open **Digi Modes → APRS → Bridge connection** to review received radio data and decoded packets, and use the normal Comms composer to send a clear packet.

The programming tab and Digi Modes share the saved radio connection. The application uses the cable for a codeplug read or write, then returns it to the normal radio data connection. Editing and saving files use the bundled editor on this computer.

![XTOC Radio Control Center with DM32 Programming selected, the attached programming cable and saved reporting settings](images/radio-programming-overview-2026-12-01.png)

*Choose DM32 Programming in Radios. Its connection, firmware and codeplug controls share the saved radio. This current application capture uses a simulated programming cable, helper and DM-32UV.*

![XCOM Radio Control Center tab bar with DM32 Programming selected](images/xcom-radio-programming-tabs-2026-12-01.png)

*XCOM uses the same Radios → DM32 Programming entry point. Current application capture; the radio connection in this walkthrough is simulated.*

## Set the person once

1. Open **Team** in XTOC, or **XTOC Data → Team · people and radio identities** in XCOM, and select the person. XCOM's normal Comms composer also provides **Team…**.
2. Enter the radio's exact APRS callsign and SSID in **Ham Call** or **Additional APRS callsigns / SSIDs**. For example, the portable and vehicle radios can have different SSIDs assigned to the same person.
3. Enter **DMR ID** when that person uses DMR. Use **Additional DMR IDs** for another radio belonging to the same person.
4. Save the person. Set their team/squad membership in the normal roster controls.
5. Share the roster through the existing export/import or backup workflow when another XTOC or XCOM device needs the same assignments.

![XTOC Team member editor showing the saved callsign, DMR ID and additional radio identities for an example person](images/team-radio-profile.png)

*Save the radio identities on the person. The example uses demonstration data.*

![XCOM Team editor showing the same person and saved radio identities](images/xcom-team-radio.png)

*XCOM saves the same identity fields and carries them in its roster exchange. The person and radio identifiers are demonstration data.*

APRS matching includes the SSID: a saved portable callsign ending in `-7` can be separate from a vehicle ending in `-9`. Additional aliases let one person use both. DMR matching uses the numeric source ID received over the DMR link. Saved assignments remain with the roster through application restarts and backups.

An unfamiliar sender appears under **Received radio assignments** in Team. Choose **Assign to person**; the application saves that identity and processes the retained report. A conflicting assignment identifies the people sharing that identity so you can correct it in Team.

![XTOC received-station assignment controls showing an example callsign ready to associate with a roster person](images/team-radio-assignment.png)

*Assign a newly received callsign to its person directly from Team. The received frame in this example is simulated.*

## Install, update and recover the radio

**Firmware flasher: BETA — Use at your own risk.** Make an original radio backup before installing or updating firmware, and keep it for recovery.

The [X Suite Radio firmware repository](https://github.com/MKme/XSuite-Radio) contains the maintained RadioFoundry-based source, build instructions and upstream-update procedure. Use its illustrated guide and technical reference when building or maintaining the firmware.

Use the installed application's bundled firmware tools with the radio's programming/data cable. Keep the radio powered and the cable connected throughout the operation. The application displays the required radio-mode and restart actions.

**Back up radio** saves the original program memory and data flash: 1 MiB of program memory and 16 MiB of radio data. Retain this complete original-radio backup for firmware recovery. Codeplug working files and the snapshot saved before a codeplug write preserve the operating records being edited; review the editor's displayed ID-database scope for those copies.

1. Open **Radios → DM32 Programming**, choose **Find radios** and select the attached radio.
2. In XTOC, open **Firmware & recovery**. In XCOM, expand **Radio firmware · backup, install and restore**.
3. Choose **Back up radio** and wait for completion. The panel shows the folder where backups are saved on this computer, the selected backup's full location and the operation's progress. The application retains the original firmware and radio data for recovery.
4. Select the matching **Original backup**, then choose **Install / update firmware** in XTOC. In XCOM, choose the matching **Saved backup** and **Install / update X Suite Radio**. Review any channel-conversion notes presented for the stock radio, and accept the installation when ready.
5. Follow the displayed radio-mode instructions. Wait for the completion result and restart the radio when requested.
6. Choose **Connect radio** and read its identity and state. Check the carried-over channels and save the field-reporting choices below.

![XTOC Firmware and recovery controls showing a Verified original backup, its saved location and enabled Install / update firmware action](images/radio-programming-backup-verified-2026-12-01.png)

*A Verified original backup enables Install / update firmware, with its saved location displayed below. This current application capture uses a simulated helper, cable and radio; review the BETA warning before installation.*

![XCOM firmware controls showing a Verified saved backup, its location and enabled Install / update X Suite Radio action](images/xcom-radio-programming-backup-verified-2026-12-01.png)

*A Verified Saved backup enables Install / update X Suite Radio. Its location and completed verification remain visible below. This current application capture uses a simulated helper, cable, radio and backup.*

For recovery in XTOC, select that radio's **Original backup** and choose **Restore original firmware**. In XCOM, choose its **Saved backup** and **Restore selected backup**. Keep the original backup with the radio's maintenance records. The firmware tools check the selected package and backup before writing, preserve the radio's own voice codec through the supported local process, and show progress and recovery instructions in the application.

In either application, an unfinished backup remains listed as **Needs verification** after reopening. Select it under XTOC's **Original backup** or XCOM's **Saved backup**, keep the same radio connected and choose **Verify saved backup**. The application compares the saved memories with the attached radio and marks the backup **Verified** when the checks succeed. Select that verified backup to enable XTOC's **Install / update firmware** or XCOM's **Install / update X Suite Radio**. If files need another read, follow the panel's recovery action; the existing saved files are preserved.

![XTOC Firmware and recovery panel showing an interrupted backup selected as Needs verification, its saved folder and the Verify saved backup action](images/radio-programming-backup-recovery-2026-12-01.png)

*Select the unfinished copy and choose Verify saved backup with the same radio connected. This current application capture uses a simulated helper, cable, radio and backup location.*

![XCOM firmware panel showing an unfinished Saved backup marked Needs verification, its location and the Verify saved backup action](images/xcom-radio-programming-backup-recovery-2026-12-01.png)

*XCOM keeps the unfinished copy available for Verify saved backup and explains the recovery action beside its saved location. This current application capture uses a simulated helper, cable, radio and backup location.*

Use **Cancel backup operation** to stop a backup or backup verification safely. After reconnecting a cable or restarting the radio as instructed, choose **Refresh radio status** to read the current state. The panel explains the next action whenever installation is waiting for a radio, a verified backup or another operation to finish.

## Edit the codeplug offline

In **Radios → DM32 Programming**, scroll to **Offline codeplug editor** below the connection and firmware controls. The bundled **DM32 codeplug editor** opens there. A codeplug holds the radio identity, channels, zones, contacts and related operating settings. Saved files and editing controls remain available when the internet is disconnected.

### Read the radio or open a saved file

1. Select the attached radio in the programming controls and choose **Read from Radio** in the editor. Keep the cable connected until the read result shows the channel and contact counts.
2. If **Read ID Database** is offered, choose it to include the radio's stored DMR names. **Skip** keeps that database on the radio; the editor identifies the skipped database in its status.
3. Choose **Save → Codeplug File (.bin)** to keep the read codeplug as a local working copy before editing.
4. To continue an earlier job, choose **Open File** and select the saved BIN, CSV table, CSV ZIP, qdmr YAML or CHIRP file. Read the import summary and any conversion notes, then review the resulting records.

Read the DMR ID database when you want its names included in the saved BIN working copy. A **Skip** result identifies the database retained on the radio while the other settings are edited.

To prepare a channel plan before a radio is connected, save any open work and choose **New**. Fill in **Radio**, add the channels, contacts and zones below, then save the BIN file. Open that file when the intended DM-32UV is available and review **Problems** before writing it.

The editor restores its saved draft when you reopen it in the same application/browser profile. **Undo** and **Redo** move through edits and imports. **Save** creates a portable file you can keep with the radio or open on another computer. Save the current work before choosing **New** or replacing it with another file or radio read.

### Set the radio identity and channels

Use **Radio** for the codeplug's **DMR ID**, **Radio Name** and other general settings. Radio Name usually holds the operator's callsign and is sent as the talker alias. Save the corresponding callsign/SSID and DMR ID on the person in **Team** as described in **Set the person once**.

In **Channels**, add a channel or select an existing row and choose **Edit**. Give it a useful name, choose the mode, enter the agreed receive/transmit frequencies and set the available power, bandwidth, tones or DMR fields. A DMR channel can refer to a saved contact and RX group list. Save the record, then check its row in the table. Duplicate a similar channel when that is the quickest way to build the next one.

Use the channel settings appropriate to your frequencies, radio service and operator privileges. The editor presents the fields available for the selected mode and connected firmware.

![Bundled DM32 codeplug editor Channels table with an example FM channel, receive/transmit frequency, power, bandwidth and tone fields](images/codeplug-channels-2026-12-01.png)

*Add or edit the channel, then check its table row. This current editor capture uses an offline demonstration file; the example frequency is illustrative. Review Problems before writing.*

### Arrange zones, contacts and operating lists

| Editor section | What to prepare |
| --- | --- |
| **Zones** | Named groups of channels, with the channels in the order wanted on the radio |
| **Contacts** | Named DMR people or groups and their numeric IDs |
| **RX Group Lists** | The contacts a DMR channel should receive |
| **DTMF Contacts** | Named DTMF sequences used by the radio |
| **APRS** | The APRS configurations referenced by the channels |
| **Systems** | System and channel-mode settings offered by the connected firmware |
| **DMR ID Database** | A local lookup database of names for received DMR IDs |
| **Problems** | Records and fields that need attention before saving or writing |

Create the contacts and lists a channel needs, then return to **Channels** and choose those records. Add the completed channels to their zones. Open **Problems**, select a listed item and correct the identified field; check again before writing.

![Codeplug editor Zones table with an example zone and controls to add, duplicate and arrange zones](images/codeplug-zones-2026-12-01.png)

*Create a zone, open its edit control and add the required channels. This current editor capture shows an offline demonstration zone awaiting channel assignment.*

![Codeplug editor Contacts table with an example DMR group, numeric ID and call type](images/codeplug-contacts-2026-12-01.png)

*Prepare the named contact and call type before selecting it on a DMR channel. Current editor capture with demonstration contact data.*

### Maintain the DMR ID database from a local CSV

Open **DMR ID Database** and choose **Open user.csv** to load a locally saved RadioID-format user file. Choose the records or regions required by the radio and review the record count. **Write ID Database** prepares that database in the editor. Use the main **Write to Radio** action when you are ready to send the prepared codeplug and database to the connected radio.

Review any displayed capacity or format notes before accepting a database write. If the earlier radio read skipped its ID database, the editor's status identifies that retained database while you work on the other codeplug settings.

![Codeplug editor DMR ID Database page with a local user CSV loaded and region filtering controls](images/codeplug-id-database-2026-12-01.png)

*Open a saved user.csv and filter the records required for the radio. This current editor capture uses one synthetic local CSV record and makes no external data request.*

### Save files and exchange tables

Use **Save → Codeplug File (.bin)** for a complete editor working copy. Choose a named table's **CSV** export to exchange that table, or **All Tables as CSV (.zip)** to keep the exported tables together. **qdmr YAML (.yaml)** and **CHIRP channel list (.csv)** provide their corresponding exchange formats. Read the displayed export notes and retain the BIN working copy alongside an exchange file.

For a large change, save a new file before and after the edit so the previous plan remains easy to reopen. The original firmware backup and codeplug working files serve different purposes: the original backup retains the radio's original program and flash data for firmware recovery; the codeplug files preserve the channel plan and operating records you are editing.

![Codeplug editor Save menu offering a BIN working file, CSV tables, ZIP, qdmr YAML and CHIRP channel list](images/codeplug-save-formats-2026-12-01.png)

*Keep the BIN working copy, then choose the exchange format needed. This current editor capture uses a restored demonstration draft.*

### Write the changes and return to radio data

1. Save the edited **Codeplug File (.bin)** and resolve the entries shown in **Problems**.
2. Keep the intended radio selected and choose **Write to Radio**. Review the changed-data summary and the ID-database scope shown for that write.
3. Keep the radio powered and cable connected until the application reports that the data was sent and verified. Before writing, the application reads the original regions being changed and saves a codeplug snapshot on this computer.
4. Read the verified result, return to the programming controls and confirm the radio identity and connection state.
5. Open **Digi Modes → APRS → Bridge connection**. Received radio data and supported packets continue through the same saved connection. Keep packet auto-import enabled to place complete incoming reports into the normal inbox, timeline and map.

![Codeplug editor reporting that the DM-32UV now holds the codeplug with bytes sent and verified and Problems at zero](images/codeplug-write-verified-2026-12-01.png)

*Wait for the sent-and-verified result before leaving the operation. This current editor capture uses a simulated DM-32UV and programming cable; it illustrates the completion message.*

The automatic snapshot is a `.bin` file with a matching `.json` record in the application's `radio-codeplugs` folder beside its saved receiver settings. Its record gives the radio identity, file size, checksum and database scope. The DMR ID database is included when that database is changed by the write. Otherwise the record explicitly lists the omitted content as **DMR ID database records not changed by this operation**; those records remain on the radio. Retain the separate complete original-radio backup for firmware recovery.

If a cable is removed or an operation stops, keep the editor draft and saved files. Follow the panel's recovery action, reconnect the same radio and refresh its status. Read the radio again when requested before retrying a write. The full original-radio backup remains available in the firmware recovery controls.

## Connect the receiving radio

Use a DM-32UV running X Suite Radio firmware, its programming/data cable and the installed XTOC or XCOM application. Keep the radio's normal operating callsign/DMR ID and the agreed channel settings. Select frequencies, power, bandwidth and radio service appropriate to the operators and deployment. The APRS profile carries clear reports.

1. Connect the radio's programming cable to the computer and switch the radio on.
2. Open **Radios → DM32 Programming** and locate **X Suite Radio · DM-32UV**.
3. Choose **Find radios**, select the connected radio and choose **APRS / AX.25** or **DMR data** using XTOC's **Radio path** or XCOM's **Packet mode**.
4. Choose **Connect radio**. Read the connected callsign/DMR ID, GPS state and radio activity shown below the controls.
5. Keep automatic packet import enabled. Send **Check in / OK** from a field radio and open that person's entry in Team and Check-ins.

The connection is saved. The application restores it and reconnects when the radio returns. **Find radios** refreshes the device list after changing a cable or computer port. The direct X Suite connection uses the radio's normal host link over the programming cable.

![XCOM X Suite Radio connection and automatic reporting settings for an example DM-32UV](images/xcom-radio-programming-settings-2026-12-01.png)

*Select the programming-cable radio and its reporting path. The connected device and readings in this example are simulated.*

![XCOM Digi Modes APRS Bridge connection showing connected status and its link to Radios DM32 Programming](images/xcom-radio-digi-controls-2026-12-01.png)

*Return to Digi Modes for received data and decoded packets. The saved programming-cable connection remains available here. This current application capture uses a simulated helper, cable and traffic.*

An existing KISS TNC or suitable FM radio/audio interface can also receive APRS. Use the corresponding normal **Digi Modes → APRS** connection. The same Team assignments apply to supported decoded positions and structured reports arriving through those paths.

### Connect a DM-32UV to ATAK

On the coordinator's Android device, use a matching pair of ATAK-CIV and takRF versions. The takRF 0.9.0 release targets ATAK-CIV 5.6.0. Connect the powered DM-32UV to its USB-serial programming cable and plug the cable into the phone through a USB OTG adapter. Grant takRF access to the USB device when Android asks. Open takRF in ATAK. It reads the radio ID, channel and talkgroup over the cable.

Use a separate DMR ID for each radio and select matching channel, color code and timeslot settings. To use the connected radio's GPS for the phone, turn on GPS on the radio and select **takRF radio GPS** in ATAK's **Location Input Manager**. That selects the coordinator's location source. A volunteer's location comes from the volunteer's own radio.

### Text a volunteer and see their position

1. On the volunteer's handset, use **Settings → Connections → Message format → ETSI IP** or **TMS**. Select the coordinator's private DMR contact, open its actions and choose **Message**. Send a short identifying text. On the phone it opens a private GeoChat associated with the sender's DMR ID.
2. Reply in the same GeoChat. On the volunteer's DM-32UV, press **OK → 2 (Messages)** and open the reply. Choose **Reply “OK”** or **Reply “On my way”**. To write a longer reply, press **#**, choose **Message** and then **Write...**.
3. For a live map position, enable GPS on the volunteer radio, obtain a fix and enable **Settings → Location → Answer GPS requests**. In takRF, **Ask quiet stations for position** can request a fix from a station it has heard. A received LRRP location report supplies the volunteer's map marker and contact. A text can arrive before the first location report.

When both people have ATAK and takRF, share a point from the map or send a private or group GeoChat through the connected radios. An ordinary DMR contact receives private texts. takRF documents its supported versions, radios and connection settings in its [DMR guide](https://takrf.com/dmr/) and [radio interface guide](https://takrf.com/radio-interfacing/).

### Send an SOS or supply request to GeoChat

If the volunteer already uses X Suite reports, turn on **Tools → X Suite → X1 to USB GeoChat** once on the coordinator's cable-connected radio. Set the volunteer's DMR reporting destination to the coordinator's private DMR ID. A normal short press on **Request water**, **SOS - send** or **All clear - send** now reaches takRF as readable GeoChat. The coordinator's handset keeps the original X1 report. Turn the setting off on that radio to receive the original packet text over USB again.

![DM-32UV firmware simulator with X1 to USB GeoChat enabled on the coordinator radio](images/dm32-atak-usb-chat.png)

*Enable report translation on the radio plugged into the phone. It remembers the selection after restart.*

In **Tools → X Suite**, highlight **Request water** and hold **OK**. Set the quantity, priority and any note. Check **DMR recipient** and select the coordinator's private contact or the agreed talkgroup. Choose **Send ATAK text**. The coordinator receives a readable GeoChat with the request, quantity, priority and the handset's coordinates when it has a GPS fix. If the radio is busy, let the current transmission finish and choose **Send ATAK text** again. The editor keeps the draft.

![DM-32UV firmware simulator with Request water, quantity two, a private recipient and Send ATAK text selected](images/dm32-atak-request.png)

*The handset simulator shows a request for two units of water. The selected destination is private DMR contact 10001.*

For distress, hold **OK** on **SOS - send**, check the recipient and choose **Send ATAK text**. Use the same procedure with **All clear - send** to update the recipient. These actions send messages to GeoChat. Ask for a reply to confirm someone saw them. A short press of **OK** sends the structured X Suite report to XTOC/XCOM and controls its persistent SOS status.

### Navigate to a meeting point shared from ATAK

1. On the coordinator's phone, open takRF settings. Under **Compact encoding**, turn **Compact messages** off. Use the default takRF data port, **4190**. On the ATAK map, name a spot such as *Shelter entrance*, then share it over takRF on the volunteer radio's selected talkgroup.
2. On the handset, open **Tools → X Suite → ATAK meeting point**. Choose **Show latest point** to see the name, sending radio ID and coordinates. If the screen is waiting for a point, check the talkgroup and encoding, share the spot again, then choose **Show latest point**.
3. Select **Navigate to point**. With a fresh handset GPS fix, the screen shows the straight-line distance, compass direction and bearing in degrees. If the radio asks for a fix, enable GPS and move where the handset can see the sky. Navigation resumes as soon as a fresh fix is available.
4. Another point can arrive while you are walking. Choose **Show latest point** to preview it and **Navigate to point** to accept it. Choose **Stop navigation** when finished. The handset keeps the meeting point for the current power session.

![DM-32UV firmware simulator displaying the Shelter entrance waypoint and the distance and bearing from a simulated GPS fix](images/dm32-atak-navigate.png)

*In the handset simulator, Shelter entrance is approximately 330 metres north of the volunteer.*

## Enable automatic check-ins

On the field radio, open **Tools → X Suite**. **Automatic check-ins** starts off so you can establish the intended radio channel before enabling reporting. Its saved default **Report interval** is five minutes.

![DM-32UV X Suite menu showing quick field reports and automatic check-in settings](images/dm32-menu.png)

*Actual firmware UI running in the radio simulator. Select the required field action with the radio's menu keys.*

1. Select **Send via** to choose **APRS**, **DMR** or **Both**.
2. Select **Report interval** to choose the reporting interval for the team.
3. Set **Movement reporting** when position updates should also follow movement. Its choices are off, 100, 250, 500 or 1,000 metres.
4. Enable **Automatic check-ins**.
5. Wait for a current GPS fix, then confirm the first automatic update in XTOC or XCOM.

![DM-32UV automatic check-in setting enabled in the X Suite menu](images/dm32-automatic.png)

*Actual firmware simulator showing the saved automatic reporting choice; radio traffic in the simulator is simulated.*

From XTOC, **Radio settings** opens the same saved field-reporting configuration. Set **Automatic check-ins**, **Report path**, **Interval (seconds)** and **Movement (metres)**. Enter the receiving station's **TOC callsign** or **TOC DMR ID / talkgroup** as appropriate, select **DMR talkgroup** when applicable, then choose **Save to radio**.

DMR uses the radio's selected channel/contact when the TOC destination is unset; an explicit TOC DMR ID overrides it.

![XTOC X Suite Radio card showing the connected programming cable and saved automatic reporting settings](images/radio-programming-settings-2026-12-01.png)

*XTOC discovers the selected cable and reads back the radio settings. The example device, GPS readings and helper responses are simulated.*

In XCOM, expand **Automatic reports and radio destination** and choose **Read radio settings**. Use **Send using** for the report path, **TOC APRS callsign/SSID** for the receiving APRS station and **Save radio settings** to store the choices. Both applications read back the saved settings.

Automatic reporting uses the radio's position service. The radio defers ordinary reporting while a voice call needs the channel and resumes afterward. Read the GPS state and report age when locating a person. A selected assistance report can be sent while GPS is acquiring; its report carries the available location state.

## Send a report from the radio

Open **Tools → X Suite** and select the required action. A complete quick action queues its report immediately. Use **Check in / OK** to send the current position and normal status, **Returning to base** for the return movement, or **Arrived** at the destination.

For a report that needs more detail, hold **OK** on its menu choice to open **Edit report**. Set **Text / note**, **Quantity / count** or **Priority** as appropriate, then select **Send report**. **Write message** opens the short MESSAGE editor directly. The standard presets remain available as immediate choices.

![DM-32UV Edit report screen with note, quantity, priority and Send report choices](images/dm32-edit-report.png)

*Hold OK to edit a report before sending. This is the actual firmware UI in the radio simulator.*

![DM-32UV existing text editor entering a note for the selected field report](images/dm32-text-editor.png)

*Use the radio's existing text editor for a short note. Actual firmware simulator capture with demonstration text.*

![DM-32UV Write message text editor with a short reply entered using the radio keypad](images/dm32-typed-message.png)

*Write message uses the existing keypad text editor. This actual firmware simulator capture shows the demonstration reply “OK”.*

| Choice | Field use |
| --- | --- |
| **SOS - send** | Immediate distress report with the available position |
| **Need medical help** | Medical assistance request |
| **Need assistance** | General assistance request |
| **Status report** | Short SITREP |
| **Report observation** | CONTACT report |
| **Report hazard** | Hazard EVENT |
| **Request water / food / fuel / medical supplies / transport / equipment** | Preset resource request |
| **Task acknowledged** | Acknowledge the received task |
| **Task completed** | Report task completion |
| **Reply: received** | Short message reply |

The common transfer path carries the existing clear XTOC report families. Use XTOC/XCOM's normal composer for detailed tasks, messages, assets, missions, routes, zones and phase lines; supported received reports appear under **Received reports** on the radio. Longer payloads travel as bounded parts and are imported after completion.

![DM-32UV Received reports screen decoding an incoming MESSAGE with checkpoint instructions](images/dm32-received-report.png)

*Open Received reports to read the decoded field instruction. Actual firmware simulator with a simulated MESSAGE from the receiving station.*

## SOS and all clear

Select **SOS - send** for the radio's distress action. XTOC/XCOM links the report to its person and shows an active radio alert. Subsequent automatic check-ins continue to update the position while the distress state remains active. Radio and application restarts preserve that state.

![DM-32UV X Suite screen showing SOS selected through its one-choice report menu](images/dm32-sos.png)

*Actual firmware simulator after the SOS action. The radio and RF path in this illustration are simulated.*

![XTOC Team view showing an active SOS for the matched example person after another automatic position report](images/team-radio-sos.png)

*The SOS remains active while position reports continue. The example uses simulated incoming radio frames.*

When the situation is resolved, select **All clear - send** on the same radio. The application clears the active distress state after importing that explicit report. A routine OK check-in or ordinary message continues the communication history while preserving the SOS state.

![DM-32UV firmware showing the received confirmation state for a submitted report](images/dm32-confirmed.png)

*The radio displays the received application confirmation. This actual firmware simulator capture uses a simulated confirmation frame.*

Use the deployment's normal emergency voice procedure alongside the radio report. Select the appropriate P.A.C.E. fallback when an expected receiving station is unavailable.

## Send from XTOC or XCOM to the field

In XTOC, open **Communication → Create packet**, choose the packet type and fill its normal fields. Set **Transport profile** to **APRS / DMR Radio**, then choose **CLEAR + Copy** to stage the existing packet. Under **Radio recipients**, choose the saved person, **Team ·** followed by a squad name, **All saved team radios**, or **All radios on selected channel**. **Use packet destination** uses the person addressed in a destination-bearing packet. Choose **Send via APRS** or **Send via DMR**, matching the connected radio's saved **Radio path**.

![XTOC Communication workspace with the existing MESSAGE form and saved radio recipient beside it](images/radio-composer-overview.png)

*The normal composer and radio transfer controls share the same workspace. Demonstration message and simulated radio connection.*

![XTOC existing MESSAGE subject, message text and CLEAR plus Copy controls](images/radio-compose-fields.png)

*Fill the normal MESSAGE fields, then choose CLEAR + Copy to stage the packet.*

![XTOC radio transfer panel with the saved person selected, staged MESSAGE and Send via APRS action](images/radio-direct-send.png)

*Choose the radio recipients beside the staged packet. This example uses the actual MESSAGE composer with demonstration data and a simulated programming-cable receiver.*

![XTOC radio transfer panel with Search One selected and the normal Send via DMR action](images/radio-direct-dmr-send.png)

*For DMR, the saved person supplies the recipient's DMR ID. This example sends to Search One's saved ID 1234567; the helper and receiver are simulated.*

In XCOM, use the existing **Comms** packet composer. **Send to** displays the saved callsign/DMR ID and the action is **Send via APRS** or **Send via DMR**. The saved radio path selects the carriage; the roster supplies the recipient's radio address.

The same composer supports short messages, tasking, resource traffic and other existing packet types. A squad selection uses the saved people in that squad. Retain the resulting packet and delivery/activity entry so you can see the actual submission and any received response.

![XCOM normal MESSAGE composer with a generated packet and its existing radio send control](images/xcom-radio-send.png)

*Create and send through the existing Comms composer. This example contains a demonstration message.*

**Queued** and **Queued on radio** record local acceptance. **Sent · unconfirmed** records a transmit result. Application confirmation records import into XTOC or XCOM.

## Keep a working field setup

Before deployment, send a check-in, an exercise assistance report and an all-clear through the intended receive path. Open the matched person's record and confirm the callsign/DMR ID, report time, location and response. Save the accepted roster and application backup.

| What needs attention | Normal recovery |
| --- | --- |
| Radio is absent from the list | Check its power and programming cable, then choose **Find radios** |
| A saved radio is reconnecting | Reconnect the cable and let the application restore the saved connection |
| Position is acquiring or old | Give the GPS antenna a suitable view of the sky and read the latest fix age |
| Traffic appears as unassigned | Open **Team → Received radio assignments** and assign its person |
| Identity is assigned twice | Correct the listed callsign/DMR assignment in Team, then process the retained traffic |
| Report remains queued | Read the radio's channel/activity state and the connected path; voice and channel availability affect sending |
| A long report has missing parts | Keep reception running for completion or resend the report through its normal delivery controls |

For receiver options, use the [Radio Control Center guide](radio-control-center.html). The [Quick Reference Handbook](xtoc-xcom-quick-reference-handbook.html) supplies the short field card; the [MILSIM](milsim-ops-x-suite-guide.html) and [Disaster Operations](disaster-ops-x-suite-guide.html) guides place this radio workflow beside their communications procedures.
