# Algorithms and Data Structures
## Assignment 0: Basic Git, GitHub & Autograder Setup

## Objectives
1. Practice the core Git workflow: **Fork → Enable Actions → Clone → Add → Commit → Push**.
2. Submit work using **incremental commits** (at least 3 new commits).
3. Verify your automated score via **GitHub Actions**.

## Grading Rubric (10 Points)
| Milestone | Task | Points |
| :--- | :--- | :---: |
| Commit 1 | Update `student.json` with your Student ID and Full Name | 2 |
| Commit 2 | Implement `sum_even()` in `warmup.py` | 3 |
| Commit 3 | Implement `BankAccount` class in `warmup.py` | 3 |
| Git Audit | At least 3 incremental commits (total >= 4 commits) | 2 |

## Step-by-Step Instructions

1. **Fork** this repository to your own GitHub account.
2. Go to the **Actions** tab in *your forked repository* and click **"I understand my workflows, go ahead and enable them"**.
3. **Clone** your forked repository to your computer:
   ```bash
   git clone https://github.com/<your-username>/ads-assignment-0.git
   cd ads-assignment-0
   ```
4. **Milestone 1 (2 pts):** Edit `student.json` with your Student ID and Full Name, then stage and commit:
   ```bash
   git add student.json
   git commit -m "chore: add student info"
   ```
5. **Milestone 2 (3 pts):** Implement `sum_even()` in `warmup.py`, then commit:
   ```bash
   git add warmup.py
   git commit -m "feat: implement sum_even"
   ```
6. **Milestone 3 (3 pts):** Implement the `BankAccount` class in `warmup.py`, then commit:
   ```bash
   git add warmup.py
   git commit -m "feat: implement BankAccount class"
   ```
7. **Push & Verify:**
   ```bash
   git push origin main
   ```
   Open the **Actions** tab on GitHub, click the latest workflow run to view your **Scorecard**, and confirm a green checkmark (✓).

## Local Testing (Optional)
You can test your code locally before pushing:
```bash
python tests/grade.py
cat summary.md
```
