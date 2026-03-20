# 📁 File Organizer

A command-line Python tool that automatically sorts files in any folder into neat subfolders by type — built as part of my Python learning journey toward **Bioinformatics research**.

---

## Why I Built This

File handling and directory management are essential skills in bioinformatics — genomics pipelines generate hundreds of files (`.fasta`, `.fastq`, `.vcf`, `.bam`) that need to be systematically organized. This project builds the exact `os` and `shutil` module skills needed for that.

---

## Features

| Feature | Description |
|---|---|
| Auto Organization | Moves files into subfolders by type (Images, Videos, Documents, Code, etc.) |
| Bioinformatics Support | Recognizes `.fasta`, `.fastq`, `.vcf`, `.bam`, `.sam`, `.gff`, and more |
| Dry Run / Preview | See what WILL happen before making any changes |
| Undo Last Action | Restore all files to their original location |
| Duplicate Handling | Renames files automatically if a conflict exists |
| Extension Mapping | View full list of supported extensions and their folders |
| Others Folder | Unknown file types go to `Others/` — nothing gets lost |

---

## How to Run

**1. Clone the repository**

```
git clone https://github.com/KartikeyAwasthi/file-organizer.git
cd file-organizer
```

**2. Run the program**

```
python file_organizer.py
```

**3. Choose your option from the menu**

```
════════════════════════════════════════════════════
       📁 FILE ORGANIZER — Kartikey Awasthi
════════════════════════════════════════════════════

  MAIN MENU
────────────────────────────────────────────────────
  1. Organize a folder (move files into subfolders)
  2. Preview organization (dry run — no changes)
  3. Show extension → folder mapping
  4. Undo last organization
  5. Exit
────────────────────────────────────────────────────
```

---

## 📊 Sample Output

```
  🚀 Organizing: C:/Users/Kartikey/Downloads
────────────────────────────────────────────────────
  ✅  report.pdf                       → Documents/
  ✅  sequence.fasta                   → Bioinformatics/
  ✅  photo.jpg                        → Images/
  ✅  analysis.py                      → Code/
  ✅  results.csv                      → Data/
  ✅  lecture.mp4                      → Videos/
  ⚠️  Duplicate renamed → notes_143021.txt

────────────────────────────────────────────────────
  ✅ Done!
  Files moved    : 7
  Folders created: 6
  Undo log saved : .organizer_undo_log.txt
```

---

## 📂 Folder Categories

| Folder | File Types |
|---|---|
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg`, `.webp` |
| Videos | `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv` |
| Audio | `.mp3`, `.wav`, `.aac`, `.flac` |
| Documents | `.pdf`, `.doc`, `.docx`, `.txt`, `.ppt`, `.xlsx` |
| Code | `.py`, `.js`, `.html`, `.css`, `.java`, `.r`, `.json` |
| Bioinformatics | `.fasta`, `.fastq`, `.vcf`, `.bam`, `.sam`, `.gff`, `.gtf` |
| Archives | `.zip`, `.rar`, `.tar`, `.gz`, `.7z` |
| Data | `.csv`, `.tsv`, `.sqlite`, `.db` |
| Others | anything not recognized above |

---

## 🔬 Connection to Bioinformatics

This project directly maps to real bioinformatics tasks:

| File Organizer | Bioinformatics Equivalent |
|---|---|
| Sorting files by extension | Separating FASTA, FASTQ, BAM files in a pipeline |
| `os.makedirs()` | Creating output directories in genome workflows |
| `shutil.move()` | Moving processed files in sequencing pipelines |
| Undo log system | Version control logic for analysis reproducibility |
| Duplicate handling | Managing replicate sample files |
| Extension mapping | File format recognition in bioinformatics tools |

---

## 🛠 Technologies Used

- **Python 3.x** — core language
- **os module** — directory traversal, path operations, folder creation
- **shutil module** — file moving and copying
- **datetime module** — timestamp-based duplicate renaming
- No external libraries required ✅

---

## 👨‍💻 Author

**Kartikey Awasthi**  
BSc Biotechnology — SGT University, Haryana  
🔬 Aspiring Bioinformatics Researcher  
🇩🇪 Learning German (B1) | Goal: MSc Bioinformatics, Germany  

[![GitHub](https://img.shields.io/badge/GitHub-KartikeyAwasthi-black?logo=github)](https://github.com/KartikeyAwasthi)

---

## 📄 License

MIT License — free to use and learn from.

---

## 🤖 AI Assistance

This project was built as part of my personal learning journey.  
I used AI to help with:

- README structure and formatting ideas
- Code review and suggestions

All code was written, tested, and understood by me.  
The project concept, biological connections, and learning  
decisions are entirely my own.
