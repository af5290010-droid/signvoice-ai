# SignVoice AI: Assistive Sign & Speech Bridge

SignVoice AI helps deaf, mute and speech-impaired people communicate. It is a single static web app: no build step, no backend and no API key.

## Project structure

```
signvoice-ai/
├── index.html           # the whole app (HTML, CSS and JavaScript in one file)
├── README.md
├── .gitignore
└── .vscode/
    └── extensions.json  # recommends the Live Server extension
```

## Run locally in VS Code

1. Open the folder: **File → Open Folder** and select `signvoice-ai`.
2. Accept the "Install recommended extensions" prompt, or install **Live Server** (by Ritwik Dey) from the Extensions tab.
3. Open `index.html`, paste the complete app code into it, and save with Ctrl+S.
4. Click **Go Live** in the bottom-right status bar. The app opens at `http://127.0.0.1:5500`.
5. Use Google Chrome or Microsoft Edge. Live speech recognition works only in these browsers.

An internet connection is needed for Tailwind CSS, Lucide icons and Google Fonts, which load from CDNs.

## Features

- **Live spoken output HUD:** shows the current sentence with an animated sound wave, Repeat Voice, speed and pitch controls, and an Emergency SOS button.
- **Quick Voice Board:** 8 one-tap communication cards and a custom phrase builder. Custom cards are saved in the browser (localStorage).
- **Smart Flex-Sensor Glove simulator:** 4 flex sensors (A0 to A3) with live bend percentages, gesture presets, and automatic gesture decoding.
- **Two-Way Chat Bridge:** type to speak for mute users, and a live voice-to-text listener for deaf users.

## Notes

- The glove is a software simulator. It matches an Arduino flex-sensor glove, but no hardware is connected.
- In Chrome, speech recognition uses Google's servers, so it needs internet access.

## Deploy

### GitHub

```bash
git init
git add .
git commit -m "SignVoice AI v1.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/signvoice-ai.git
git push -u origin main
```

Create an empty public repository named `signvoice-ai` on GitHub first, and do not add a README there.

### Vercel

1. Go to vercel.com, sign in with GitHub, and click **Add New → Project**.
2. Import the `signvoice-ai` repository.
3. Set **Framework Preset** to **Other**. Leave the Build Command and Output Directory empty.
4. Click **Deploy**. Vercel gives you a live HTTPS URL. Camera and microphone features need HTTPS.

## Credits

Built with ❤️ by Anees Fatima. SignVoice AI v1.0.
