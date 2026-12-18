![banner](python-automation-bot-banner.png)

<div align="center">

# 🤖 Python Automation Bot

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=1000&color=00C853&center=true&vCenter=true&width=480&lines=Organize+files+automatically;Clean+CSV+data+in+seconds;Check+websites+%26+extract+emails;Back+up+folders+%26+generate+passwords;Pure+Python+-+zero+dependencies" alt="Animated typing intro" />

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-None-00C853?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**A dependency-free command-line automation bot written in pure Python.**
Automate everyday computer tasks in seconds — no installation of extra packages required.

</div>

## ✨ What Can It Do?

| Command | What it does |
| --- | --- |
| `organize` | 📂 Sorts files in a folder into subfolders by type (Images, Documents, Audio, Video, Code, Archives, and more), with a safe `--dry-run` preview mode |
| `rename` | 🏷️ Batch-renames files with a prefix and numbering, e.g. `holiday_001.jpg`, `holiday_002.jpg` |
| `clean-csv` | 🧹 Removes duplicate and empty rows from a CSV file and trims whitespace |
| `check` | 🌐 Checks whether websites are online and prints their HTTP status code |
| `extract` | 📧 Extracts unique email addresses and links from any text file |
| `backup` | 💾 Backs up a whole folder into a timestamped `.zip` archive |
| `report` | 📊 Prints a folder summary — file counts by extension and total size |
| `password` | 🔐 Generates a strong, secure random password |
| `remind` | ⏰ Waits a set number of seconds, then prints a reminder message |

## 🚀 Quick Start

```bash
git clone https://github.com/shareyaislam02-bot/python-automation-bot.git
cd python-automation-bot
python automation_bot.py --help
```

Requires **Python 3.10+**. There is nothing else to install — the bot uses only the Python standard library.

## 💡 Usage Examples

```bash
# Preview how your Downloads folder would be organized (moves nothing)
python automation_bot.py organize ~/Downloads --dry-run

# Actually organize it
python automation_bot.py organize ~/Downloads

# Batch-rename photos
python automation_bot.py rename ./photos holiday

# Clean a messy CSV file
python automation_bot.py clean-csv data.csv clean_data.csv

# Check if websites are online
python automation_bot.py check https://example.com https://github.com

# Extract emails and links from a text file
python automation_bot.py extract notes.txt

# Back up a project folder to a timestamped zip
python automation_bot.py backup ./my-project

# See what's inside a folder
python automation_bot.py report ./my-project

# Generate a 20-character password
python automation_bot.py password --length 20

# Get a reminder in 60 seconds
python automation_bot.py remind 60 "Take a break!"
```

## 🛠️ Built With

- **Python 3.10+** — `argparse`, `pathlib`, `csv`, `re`, `zipfile`, `urllib`, `secrets` and other standard-library modules
- Clean, documented, type-hinted code that is easy to read and extend

## 🔮 Roadmap

- [ ] Telegram / Discord bot interface
- [ ] Web scraping commands (BeautifulSoup / Selenium)
- [ ] Scheduled automation (run tasks daily/weekly)
- [ ] Excel and PDF processing
- [ ] Email automation

## 👩‍💻 Author

**Shareya Islam — DEVELOPER**

- 🐙 GitHub ID: [shareyaislam02-bot](https://github.com/shareyaislam02-bot)
- 📧 Email: [shareyaislam02@gmail.com](mailto:shareyaislam02@gmail.com)
- 💼 Available for Python automation, web scraping, bots, APIs, and HTML/CSS/JavaScript projects on **Fiverr**

## 📩 Need a Custom Automation Bot?

Want a bot tailored to your business — web scraping, data entry automation, Telegram/Discord bots, API integrations, or AI tools? Send me a message on Fiverr or by email and let's build it! 🚀

## 📄 License

MIT — free to use, modify, and share.
