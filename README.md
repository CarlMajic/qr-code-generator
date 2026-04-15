# QR Code Generator

Generates QR codes from URLs and saves them as PNG files. Built for tagging scenic inventory pieces with links to their Google Sites info pages.

QR codes are generated locally — no third-party service, no expiration, no subscription required.

---

## Step 1 — Install Python

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the installer
2. Run the installer
3. **Important:** On the first screen, check the box that says **"Add Python to PATH"** before clicking Install
4. Complete the installation

---

## Step 2 — Download this project

1. On this GitHub page, click the green **Code** button near the top right
2. Click **Download ZIP**
3. Once downloaded, right-click the ZIP file and select **Extract All**
4. Choose a location you can find easily, like your Desktop or Documents folder

---

## Step 3 — Open a terminal

1. Press the **Windows key**, type `PowerShell`, and hit Enter
2. A blue terminal window will open

---

## Step 4 — Navigate to the project folder

In the terminal, type `cd` followed by the path to the folder you extracted. For example, if you put it on your Desktop:

```
cd C:\Users\YourName\Desktop\qr-code-generator
```

Replace `YourName` with your actual Windows username. Then press Enter.

**Tip:** You can find the full path by opening the extracted folder in File Explorer and clicking the address bar at the top — it will show the full path which you can copy and paste.

---

## Step 5 — Install dependencies

Do this once after navigating to the project folder:

```
pip install -r requirements.txt
```

Wait for it to finish. You should see a success message.

---

## Step 6 — Generate a QR code

```
python generate_qr.py
```

You will be prompted for:
1. **URL** — the full Google Sites page URL (e.g. `https://sites.google.com/...`)
2. **Filename** — what to name the output file (e.g. `spray_booth` or `spray_booth.png`)

Press Enter after each one.

---

## Where is my file?

The QR code PNG file is saved inside the project folder in a subfolder called `output`:

```
qr-code-generator\output\your_filename.png
```

Open File Explorer, navigate to your project folder, and open the `output` folder to find your image.

---

## Notes

- Output files are PNG format
- High error correction is enabled — up to 30% of the QR code can be damaged and it will still scan
- The `output/` folder is not tracked by git — generated images stay local
