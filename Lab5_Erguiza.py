# # Exercise 1
# # import csv
# # from pathlib import Path

# # # Personal details
# # student_id = "TUPM-25-0271"
# # student_name = "Lyra Eunice M. Erguiza"

# # # Define folder
# # folder = Path.home() / "Documents" / "Activity_5_Files"

# # # Load all .txt files
# # files = list(folder.glob("*.txt"))
# # results = []

# # for f in files:
# #     lines = [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
# #     words = sum(len(l.split()) for l in lines)
# #     chars = sum(len(l.replace(" ", "")) for l in lines)
# #     wpl = round(words / len(lines), 2) if lines else 0
# #     cpw = round(chars / words, 2) if words else 0
# #     results.append((f.name, len(lines), words, chars, wpl, cpw))

# # # Sort by word density highest to lowest
# # results.sort(key=lambda x: x[4], reverse=True)

# # # Display table
# # print(f"Student: {student_name} | ID: {student_id}\n")
# # print(f"{'Filename':<40} {'Lines':<8} {'Words':<8} {'Chars':<8} {'W/Line':<10} {'C/Word'}")
# # print("-" * 85)
# # for r in results:
# #     print(f"{r[0]:<40} {r[1]:<8} {r[2]:<8} {r[3]:<8} {r[4]:<10} {r[5]}")

# # print(f"\nMost content-dense : {results[0][0]}")
# # print(f"Least content-dense: {results[-1][0]}")

# # # Export to CSV
# # summary_path = folder / "content_summary.csv"
# # with summary_path.open("w", newline="", encoding="utf-8") as f:
# #     writer = csv.writer(f)
# #     writer.writerow(["Filename", "Lines", "Words", "Characters", "Words/Line", "Chars/Word"])
# #     writer.writerows(results)
# # print(f"\nSummary exported to: {summary_path}")

# EXERCISE 2
# import csv
# import string
# from pathlib import Path
# from collections import Counter

# # Personal details
# student_id = "TUPM-25-0271"
# student_name = "Lyra Eunice M. Erguiza"

# # Define folder
# folder = Path.home() / "Documents" / "Activity_5_Files"

# # Load stopwords if file exists, otherwise use default
# stopwords_file = folder / "stopwords.txt"
# if stopwords_file.exists():
#     stopwords = set(stopwords_file.read_text(encoding="utf-8").split())
# else:
#     stopwords = {"the", "is", "and", "to", "a", "in", "of",
#                  "it", "this", "was", "for", "on", "are", "with"}

# # Analyze each file
# total_freq = Counter()
# print(f"Student: {student_name} | ID: {student_id}\n")

# for f in folder.glob("*.txt"):
#     text = f.read_text(encoding="utf-8").lower()
#     text = text.translate(str.maketrans("", "", string.punctuation))
#     words = [w for w in text.split() if w not in stopwords]
#     freq = Counter(words)
#     total_freq.update(words)

#     print(f"--- {f.name} ---")
#     for word, count in freq.most_common(5):
#         print(f"  {word:<20} {count}")

# # Overall top words
# print("\n--- Overall Top 10 Words ---")
# print(f"{'Word':<20} {'Count'}")
# print("-" * 30)
# for word, count in total_freq.most_common(10):
#     print(f"{word:<20} {count}")

# # Export to CSV
# out = folder / f"word_frequency_{student_id}.csv"
# with out.open("w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Word", "Count"])
#     writer.writerows(total_freq.most_common())
# print(f"\nWord frequency exported to: {out}")

import shutil
from pathlib import Path
from datetime import datetime

# Personal details
student_id = "TUPM-25-0271"
student_name = "Lyra Eunice M. Erguiza"

# Define folders
folder = Path.home() / "Documents" / "Activity_5_Exercises"
folder.mkdir(parents=True, exist_ok=True)

backup_dir = folder / f"backup_{student_id}"
backup_dir.mkdir(exist_ok=True)

# Target file to back up
target = folder / f"intro_{student_id}.txt"

# Create sample file if it doesn't exist yet
if not target.exists():
    target.write_text(
        f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!",
        encoding="utf-8"
    )
    print(f"Sample file created: {target.name}")

# Generate timestamp and backup filename
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_name = f"{target.stem}_{student_id}_{timestamp}{target.suffix}"
backup_path = backup_dir / backup_name

# Copy file to backup folder
shutil.copy2(target, backup_path)

# Get file size
size = target.stat().st_size

# Update backup log
log_path = backup_dir / f"backup_log_{student_id}.txt"
with log_path.open("a", encoding="utf-8") as log:
    log.write(f"Student ID    : {student_id}\n")
    log.write(f"Student Name  : {student_name}\n")
    log.write(f"Original File : {target.name}\n")
    log.write(f"Timestamp     : {timestamp}\n")
    log.write(f"File Size     : {size} bytes\n")
    log.write(f"Backup Path   : {backup_path}\n")
    log.write("-" * 40 + "\n")

# Confirmation message
print(f"Backup completed for {student_id} ({student_name})")
print(f"File saved as: {backup_name}")
print(f"Log updated at: {backup_dir}")