# Riftlog for Windows

Riftlog is a personal League of Legends ranked journal. It pairs match history with your focus points, ratings, mistakes and written reviews.

## Downloads

[Browse releases and patch notes](https://github.com/DakaVaka/riftlog-releases/releases)

When a Windows release is available, download **riftlog.exe** from its Assets section. Save it in a folder you can write to. Riftlog uses Microsoft Edge WebView2.

## Updates

The first version with the built-in updater needs to be installed manually. After that, open the version button in Riftlog to see patch notes and check for updates. Choose **Update and restart** to install an available version.

Riftlog verifies the signed release manifest (`riftlog.json`) and checks the downloaded executable against the SHA-256 digest in that manifest. The app handles the manifest automatically.

## Journal and credentials

Your journal is stored under `%USERPROFILE%\.riftlog`. The update-enabled app keeps local backups in the `backups` subfolder. Use the same Windows account, Riot ID and region to reopen your journal.

Keep journal files, backups and API keys private. Never include them in a public GitHub issue. Optional AI analysis sends selected game details and written reviews to OpenAI when you run it. API charges apply.
