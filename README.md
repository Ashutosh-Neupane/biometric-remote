# Biometric Attendance Sync Tool <span style="font-size: 0.6em; font-style: italic">(For ERPNext)</span>

Python Scripts to poll your biometric attendance system _(BAS)_ for logs and sync with your ERPNext instance


## Table of Contents
 - [Pre-requisites](#pre-requisites)
 - [🚀 How to Sync When Back in Office (Docker)](#🚀-how-to-sync-when-back-in-office-docker)
 - [Usage](#usage)
    - [GUI](#gui)
    - [CLI](#cli)
 - [Setup Specifications](#setup-specifications-(for-cli))
    - [UNIX](#unix)
    - [Windows](#windows)
  - [Setting Up Config](#setting-up-config)
  - [Resources](#resources)
  - [License](#license)


## Pre-requisites
* Python 3.10+ (the Docker image uses 3.14)

## 🚀 How to Sync When Back in Office (Docker)

If you are using the **School_saas** Docker integration, follow these steps to ensure your biometric data is synced correctly when you return to the office:

### Step 1: Ensure Network Connectivity
- Power on your **K20 Pro** device and connect it to your office LAN.
- Ensure your Docker host computer is on the same network.

### Step 2: Check Configuration
- Open the `.env` file in the project root.
- Verify `K20PRO_IP` matches the device's current IP address.
- Verify `ERPNEXT_API_KEY` and `ERPNEXT_API_SECRET` are correct.

### Step 3: Start the Sync Service
From the project root directory, run:
```bash
./docker-biometric.sh start
```
*Note: This starts both ERPNext and the Biometric Sync service together.*

### Step 4: Monitor Real-Time Sync
Open the monitoring dashboard to see logs as they happen:
```bash
./monitor-biometric.sh
```
- Press `t` to test connectivity to the device.
- Press `s` to view specific sync logs.

### Step 5: How to Pull Older Logs (Re-sync)
If you need to pull logs that were missed while you were away:
1. Open the `.env` file.
2. Update `IMPORT_START_DATE` to a past date (format: `YYYYMMDD`, e.g., `20260301`).
3. Restart the service:
   ```bash
   ./docker-biometric.sh restart
   ```
The tool will automatically "rewind" and fetch all logs starting from that date. **Note:** ERPNext handles duplicates automatically; it will only create new records for punches that don't already exist in the system.

---


## Usage
There's two ways you can use this tool. If accessing the CLI is a bit of a pain for you, the GUI has a simple form to guide you through the process.

Under [/releases](https://github.com/frappe/biometric-attendance-sync-tool/releases), for a particular release download the `biometric-attendance-sync-tool-[version]-[distribution].zip` and unzip it's contents. Now from the location of the unzipped files, you can go ahead with the CLI or GUI method.

### GUI
Run the `attendance-sync` file from the folder; This should setup all it's dependencies automatically and start the GUI.

### CLI
The `erpnext_sync.py` file is the "backbone" of this project. Apart from Windows _(which has its own wrapper `erpnext_sync_win.py`)_, this file can be directly used to set up the sync tool. Further information provided in the [/Wiki](https://github.com/frappe/biometric-attendance-sync-tool/wiki).


## Setup Specifications (For CLI)

1. Setup dependencies
    ```
    cd biometric-attendance-sync-tool
      && python3 -m venv venv
      && source venv/bin/activate
      && pip install -r requirements.txt
    ```
2. Setup `local_config.py`

   Make a copy of and rename `local_config.py.template` file. [Learn More](#setting-up-config)

3. Run this script using `python3 erpnext_sync.py`

### UNIX

There's a [Wiki](https://github.com/frappe/biometric-attendance-sync-tool/wiki/Running-this-script-in-production) for this.

### Windows

Installing as a Windows service

1. Install pywin32 using `pip install pywin32`
2. Got to this repository's Directory
3. Install the windows service using `python erpnext_sync_win.py install`
4. Done

#### Update the installed windows service
    python erpnext_sync_win.py update

#### Stop the windows service
    net stop ERPNextBiometricPushService

#### To see the status of the service
    mmc Services.msc


## Setting up config
- You need to make a copy of `local_config.py.template` file and rename it to `local_config.py`
- Please fill in the relevant sections in this file as per the comments in it.
- Below are the delineation of the keys contained in `local_config.py`:
  - ERPNext connection configs:
    - `ERPNEXT_API_KEY`: The API Key of the ERPNext User
    - `ERPNEXT_API_SECRET`: The API Secret of the ERPNext User

      > Please refer to [this link](https://frappe.io/docs/user/en/guides/integration/how_to_set_up_token_based_auth#generate-a-token) to learn how to generate API key and secret for a user in ERPNext.
      > The ERPNext User who's API key and secret is used, needs to have at least the following permissions:
      > 1. Create Permissions for 'Employee Checkin' DocType.
      > 2. Write Permissions for 'Shift Type' DocType.

    - `ERPNEXT_URL`: The web address at which you would access your ERPNext. eg:`'https://yourcompany.erpnext.com'`, `'https://erp.yourcompany.com'`
    - `ERPNEXT_VERSION`: The base version of your ERPNext app. eg: 12, 13, 14
  - This script's operational configs:
    - `PULL_FREQUENCY`: The time in minutes after which a pull for punches from the biometric device and push to ERPNext is attempted again.
    - `LOGS_DIRECTORY`: The Directory in which the logs related to this script's whereabouts are stored.
      > Hint: For most cases you can leave the above two keys unchanged.
    - `IMPORT_START_DATE`: The date after which the punches are pushed to ERPNext. Expected Format: `YYYYMMDD`.
      > For some cases you would have a lot of old punches in the biometric device. But, you would want to only import punches after certain date. You could set this key appropriately. Also, you can leave this as `None` if this case does not apply to you.

> TODO: fill this section with more info to help Non-Technical Individuals.

## To build executable file for GUI
### Linux and Windows:
1. Activate virtual environment.
1. Navigate to the repository folder (where `gui.py` located) by
    ```
    cd biometric-attendance-sync-tool
    ```
1. Run the following commands:
    ```
    pip install pyinstaller
    ```

    ```
    python -m PyInstaller --name="attendance-sync" --windowed --onefile gui.py
    ```
1. The executable file `attendance-sync` created inside `dist/` folder.

### Resources

* Article on [ERPNext Documentation](https://docs.erpnext.com/docs/user/manual/en/setting-up/articles/integrating-erpnext-with-biometric-attendance-devices).
* This Repo's [/Wiki](https://github.com/frappe/biometric-attendance-sync-tool/wiki).

### License

This project is licensed under [GNU General Public License v3.0](LICENSE)