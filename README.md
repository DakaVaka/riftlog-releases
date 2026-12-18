<p align="center">
  <img src="screenshots/riftlog.png" width="72" alt="">
</p>
<h1 align="center">Riftlog</h1>
<p align="center"><strong>A ranked journal for League of Legends junglers on Windows</strong></p>
<p align="center">
  <a href="https://github.com/DakaVaka/riftlog-releases/releases/latest/download/riftlog.exe"><strong>Download for Windows</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/DakaVaka/riftlog-releases/releases">Releases and patch notes</a>
</p>

Pick a focus before you queue. After the game, import the match, rate your play from 1 to 3, and jot down what you’d do differently. Riftlog puts your notes next to the matchup and result so you can spot habits across wins and losses.

![Ranked Journal showing ten matches, with forced invades and late resets highlighted as recurring mistakes](screenshots/journal.png)

## Review Companion

Sometimes the most useful detail is **why you made the call**. Turn on Review Companion in the Journal and pause while writing a review. If a little more context would help, the companion can ask a follow-up question. You can dismiss it and keep writing.

<p align="center">
  <img src="screenshots/companion.png" width="680" alt="Review Companion asks what led a Vi player to invade after a missed mid gank against Lee Sin.">
</p>

## AI Analysis

Select a set of games to find recurring decisions in your reviews. Check the games behind each pattern and get a practice plan tailored to your rank. In this example, the next time a gank fails, the player has one thing to check before invading. **Which ally can move first?**

![Sample analysis of 30 games showing risky invades after missed ganks, supporting trends and a next-game focus](screenshots/analysis.png)

*Screenshots use fictional matches, an example Companion question and the built-in sample report.*

## Getting started

1. Download [riftlog.exe](https://github.com/DakaVaka/riftlog-releases/releases/latest/download/riftlog.exe) and save it in a folder you can write to. Riftlog uses Microsoft Edge WebView2.
2. Open **Account settings** and enter your Riot ID, region and API key from the [Riot Developer Portal](https://developer.riotgames.com/).
3. Choose **Import games** and select the matches you want to review.

Both AI features are optional and use your own OpenAI API key. API charges apply. When enabled, Review Companion sends your draft notes to OpenAI after a typing pause. AI Analysis sends selected match details and reviews when you run a report.

<details>
<summary><strong>Updates, backups and privacy</strong></summary>

Install the first version with the built-in updater manually. After that, click the version number in Riftlog to see patch notes and check for updates. Choose **Update and restart** to install an available version.

Riftlog verifies the signed release manifest (`riftlog.json`) and checks the downloaded executable against the SHA-256 digest in that manifest. The app handles the manifest automatically.

Your journal lives in `%USERPROFILE%\.riftlog`, with local backups in the `backups` subfolder. Use the same Windows account, Riot ID and region to reopen your journal.

Keep journal files, backups and API keys private. Never include them in a public GitHub issue.

</details>

---

<sub>Riftlog is an independent project and is not endorsed by Riot Games.</sub>
