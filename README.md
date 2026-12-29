# MQuicker

## Install today (current release)

```bash
git clone https://github.com/JacobK233811/MQuicker.git && cd MQuicker && python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && python checker.py
```

On Windows, activate from the folder that holds `.venv` (normally `MQuicker`): use `.venv\Scripts\activate` in Command Prompt, or `.\\.venv\\Scripts\\Activate.ps1` in PowerShell. Use these in place of `. .venv/bin/activate`. Needs Python 3. One-step installers are in review on [`revamp/open-issues`](https://github.com/JacobK233811/MQuicker/tree/revamp/open-issues) and ship in the next release. Full steps, including the current Windows and Mac setup scripts: [jacobk233811.github.io/MQuicker](https://jacobk233811.github.io/MQuicker/#install). The two-step installers download the `MQuicker-minimal` branch, which does not have `source_finder.py` yet, so it lacks the 2026-12-27 finders for asura, MangaDex and InManga. Use the clone steps above for those three sources.

To update, replace both `checker.py` and `source_finder.py`, or run `WindowsSetUp/update.ps1` on Windows or `MacSetUp/update.sh` on Mac; both files are needed because `checker.py` imports `source_finder.py`.

Maintainer guide: see [docs/MAINTAINING.md](docs/MAINTAINING.md) for how the project fits together, how to add a source site, the rule for keeping the README and the site in step, and common fixes.

Windows test guide for the three new finders (asura, MangaDex, InManga): [docs/WINDOWS-SMOKE-TEST.md](docs/WINDOWS-SMOKE-TEST.md).

Common errors and what to do: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

## Tests

Every push and every pull request runs the tests in `tests/` on Linux and Windows through GitHub Actions (`.github/workflows/tests.yml`). The tests check the finders for asura, MangaDex, and InManga on saved HTML pages, that the README Source list matches `checker.py`, and that the update scripts download the local modules. The tests do not use the network or Qt. A red run means something broke on that platform. Open the run log, find the failing test, and run `python -m unittest discover -s tests -v` on that platform.

<p>Stop clicking through endless links to see if there is a new chapter available. This Python script lets you <a href="README.md#function-directory">list all your favorite mangas</a> and then checks each one's latest chapter against your most recently read chapter. Currently <a href="README.md#codes">supports web comics from</a> 11 source codes listed under Source: Mangelo, ReadMng, Kakalot, WP, MR, lh, asura, Zero, ManhuaScan, MangaDex, and InManga. On 2026-12-27, 5 of the 11 work (WP, MR, asura, MangaDex and InManga); Mangelo, ReadMng, Kakalot, ManhuaScan and Zero do not work today. See <a href="docs/SOURCE-HEALTH.md">docs/SOURCE-HEALTH.md</a>.</p>

When <a href="https://jacobk233811.github.io/MQuicker">setting up for yourself</a>, follow the linked steps for your OS. All Windows Users should go through Two-Step Install, regardless of having Python. Mac Users should go through the Two-Step Install if they do not have Python and One-Step Install if they do. To join our Discord community, <a href="https://discord.gg/f7r8Emws8G">use this link</a>. Anyone there will happily help you with installation or discuss manga with you.

Windows Users who use the Two-Step Powershell Install can run in one click! Two-Step Install for Mac is available and has similar functionality. After using Two-Step or One-Step Install on Mac, run <em>sh ~/launch.sh</em> to start the program. On Windows, run <em>powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1</em> or use the "MQuicker - For Desktop" shortcut. <b>Choose Show All to see it work and Primer to customize for yourself on first use.</b>

<img src="mcheck_ex.png" alt="Screenshot of MQuicker in IPython on Windows: a() lists every manga with its newest chapter and a link, and n() lists only manga with a new chapter and a link."/>

<h2><b>For Demo Video, Ctrl+Click</b></h2>
<a href="https://youtu.be/AyZsZzuTAPg/" target="_blank">YouTube Recording</a>

 
# Function Directory
<ol>
  <li>a() - Shows all manga on your list with the latest chapter released.</li>
  <li>n() - Shows all manga on your list where you have not read the latest chapter released.</li>
  <li>s() - Saves all manga on your list with the latest chapter released to a text file at saved/MMDDYY.txt (month, day, two-digit year: saved/122726.txt is 27 Dec 2026).</li>
  <li>change_current() - Iterates through every manga on your list and lets you change the latest chapter read and status. Easily skip through with the Enter key.</li>
  <li>add() - Add a manga to your list by providing the Name (no requirements), Link (include the https://), Source Code (see Source in Codes below), Current Chapter, and Status Code.</li>
  <li>primer() - Adjusts the initial list.txt file containing which mangas you'd like to track and latest.txt file containing what chapter you are on (both found within the saved folder).</li>
  <li>rate() - Lets you rate all the manga on your list on a variety of criteria including but not limited to Overall, Action, and Happy.</li>
</ol>

# Codes

### Status - The main difference between the three lies with automatic aligning of your latest chapter read with the latest released for utd. The other two depend upon Change Current.
<ul>
  <li>utd = up to date</li>
  <li>wip = work in progess</li>
  <li>yts = yet to start</li>
</ul>

### Source - There is a select list of supported manga sites that is continuously growing. Names are case-sensitive.
<ul>
  <li>manganato.com -> Mangelo</li>
  <li>readmng.com -> ReadMng</li>
  <li>mangakakalot.tv -> Kakalot</li>
  <li>pmscans.com & manhuaplus.com & isekaiscanmanga.com & mangaeffect.com & muheroacademia.com & mangalogy.com & manhwaworld.com & other WordPress sites -> WP</li>
  <li>mangaread.org & mangaeffect.com & other WordPress sites -> MR</li>
  <li>lhtranslation.net -> lh</li>
  <li>asurascans.com -> asura</li>
  <li>zscans.com & leviatanscans.com -> Zero</li>
  <li>manhuascan.com -> ManhuaScan</li>
  <li>mangadex.org -> MangaDex</li>
  <li>inmanga.com -> InManga</li>
 </ul>

Status on 2026-12-27 ([docs/SOURCE-HEALTH.md](docs/SOURCE-HEALTH.md)): **WP, MR, asura, MangaDex and InManga work** in the code. **Mangelo, ReadMng, Kakalot, ManhuaScan and Zero do not work today**: the site is down, the site is for sale, or the address goes to a news site. **lh** loads in a browser, but it has one 2021 post only and the old `a.chapter` selector is still in the code. Two WP addresses need a decision from Jacob: muheroacademia.com is a "domain for sale" page, and mangaeffect.com redirects to www.mangaread.org.
 
<h3>Tier - My personal rankings of the "starter pack" manga as seen in <a href="tier.txt">tier.txt</a>. Intended to help selective new readers choose only the best. Found as (#) in manga names.</h3>
<ol>
  <li>The Top Tier reserved for my favorites.</li>
  <li>The Middle Tier for all the manga I really liked.</li>
  <li>The Bottom Tier holds manga that I liked some parts and not others. </li>
 </ol>
 Note: I read and enjoyed all manga within the initial list.txt file so don't take this to mean Tier 2 or 3 are low quality.
 
<h3> Categories - My personal categories for the "starter pack" manga as seen in <a href="categories.txt">categories.txt</a>. Intended to help readers identify preferences. Found as [Abcd] in manga names.</h3>
<ol>
  <li>System Leveling - Worlds where there exists a system of some sort that allows "players" or "hunters" to level up and become physically stronger.</li>
  <li>Culivator Reincarnation - The main character reincarnated and uses his knowledge to cultivate faster. More fantastical/magical than below.</li>
  <li>Martial Reincarnation - The main character reincarnated and uses his knowledge to train faster. More realistic than above.</li>
  <li>Plot Heavy - Stories where the action takes a backseat to adventure and character development.</li>
  <li>Underdog Cultivator - Someone, typically the weakest character, miraculously acquires an artifact or method to rise up and become the strongest.</li>
  <li>Virtual Reality Game - Worlds where there exists a very popular VR game that the main character enters and becomes famous within.</li>
 </ol>
 Note: Order of categories does not mark my preferences.
