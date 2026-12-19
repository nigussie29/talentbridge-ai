# TalentBridge AI Career Analyzer

## Live Demo

Try the app here:

https://talentbridge-ai.streamlit.app/

## GitHub Repository

https://github.com/nigussie29/talentbridge-ai

---

## Find live jobs

The public landing page searches the Greenhouse job boards for Cloudflare,
Datadog, and GitLab. Filter titles, companies, and locations, then open the
employer's application page. This catalog covers the listed employers.

Job discovery and the fictional résumé example work without an account.
Signed-in users can load an employer listing into the private résumé-match
workspace. Search filters and résumé contents stay in TalentBridge. Only
public board and listing identifiers are sent to Greenhouse.

## Project Overview

TalentBridge AI is an AI-powered career readiness and training platform. It helps job seekers, HR teams, recruiters, training centers, students, teachers, career changers, and early-career professionals understand whether a candidate is ready for a target role.

Many people want to enter the AI and data industry but do not know what skills they are missing. Many HR teams also need a clearer way to evaluate whether a candidate should be interviewed, trained, or guided through a learning path.

TalentBridge AI solves this problem by allowing users to:

* Upload a resume PDF
* Paste resume text
* Paste a job description
* Detect technical and communication skills
* Detect job-required skills
* Compare resume skills with job requirements
* Calculate a job match score
* Identify matched and missing skills
* Generate a personalized course plan
* Generate a portfolio evidence checklist
* Generate an HR candidate report
* Generate a training center learning pathway
* Download full reports
* Analyze career readiness manually or from resume text

This project was built as a professional AI/data portfolio project and as the foundation for a marketable career readiness platform.

---

## Product Vision

TalentBridge AI is more than a resume scanner.

It is designed to become a career readiness and training system that answers three important questions:

```text
Is this person ready for the job?
If not, what skills are missing?
What learning path will help this person become ready?
```

The long-term goal is to support:

* Job seekers preparing for AI and data roles
* HR teams screening candidates
* Training centers building student learning pathways
* Career changers moving into technology roles
* Schools and workforce programs preparing learners for real jobs

---

## User Modes

TalentBridge AI currently supports three user modes.

### Job Seeker Mode

Job Seeker Mode helps users:

* Compare their resume with a job description
* See their job match score
* Identify missing skills
* Receive a personalized course plan
* Receive a portfolio evidence checklist
* Download a full job seeker report

### HR / Recruiter Mode

HR / Recruiter Mode helps recruiters and hiring teams:

* Compare candidate resumes with job descriptions
* Identify candidate strengths
* Identify candidate skill gaps
* Generate an HR candidate report
* Decide whether a candidate is interview-ready, needs training, or is not ready yet
* Download a full HR-style candidate report

### Training Center Mode

Training Center Mode helps schools, bootcamps, and workforce programs:

* Convert missing skills into a weekly learning pathway
* Support students and career changers
* Create training plans based on real job descriptions
* Download a learning pathway report

---

## Target Careers

The app currently supports:

* AI Engineer
* Data Analyst
* Machine Learning Engineer
* AI Education Specialist
* QA Analyst / Data Quality Analyst

---

## Key Features

### Beta Test Center

Signed-in users can run a structured beta session for their locked role: Job
Seeker, HR / Recruiter, or Training Center. Each role receives four practical
scenarios with an expected result, a completion checklist, 1–5 experience
ratings, issue severity, and privacy-safe feedback fields.

The center calculates a clear Passed, Needs Review, or Blocked result and
creates a downloadable feedback report. Feedback remains in the current
browser session, is not written to a new database table, and intentionally
excludes résumé and job-description text. Testers are instructed to use only
fictional, public, or consented data.

### PDF Resume Upload

Users can upload a PDF resume. The app extracts resume text and uses it for skill detection and job matching.

### Private Resume Library

Signed-in users can save PDF resumes in a private Supabase Storage bucket and
reuse them in later sessions. Each file is stored inside its owner's folder,
protected by row-level security, limited to PDF format and 5 MB, and recorded in
private resume metadata. Duplicate uploads are detected by file hash.

### Reusable Input Library

Signed-in users can save job descriptions privately with a job title, optional
company name, and optional source URL. A saved job can be selected later and
loaded back into the comparison form without copying and pasting it again.
Loaded records can be updated or permanently deleted by their owner.

Saved analyses also restore their original résumé text and job-description text
into the input form. This makes it possible to rerun a previous comparison,
change the target career, or edit one input without rebuilding the analysis from
scratch. Job-description records are protected by Supabase row-level security,
and duplicate descriptions are detected by content hash.

### Saved Analysis Comparison

Signed-in users with at least two private saved analyses can compare an older
result with a newer one. The comparison shows before-and-after changes for Job
Description Match, Semantic Match, Target Career Match, and the
Evidence-Adjusted Requirement Score. It also identifies newly matched skills,
skills no longer matched, remaining gaps, and stronger or weaker résumé
evidence.

For a consistent comparison, both saved inputs are evaluated with the current
TalentBridge rules. The app warns when the target career or job description
changed between the two analyses, because those changes affect how score
differences should be interpreted. This feature uses the existing private saved
analysis records and requires no additional database migration.

### Saved Analysis Progress Dashboard

Signed-in users can turn comparable saved analyses into a chronological
progress dashboard. After filtering by target career, TalentBridge groups
records by normalized job description and charts Job Description Match,
Semantic Match, Target Career Match, and Evidence-Adjusted Requirement Score.
The dashboard also summarizes earliest-to-latest changes, skills gained, skills
no longer matched, and remaining gaps.

Analyses from different job postings are never combined into one progress
trend. The app separates distinct postings and warns about single records that
cannot yet form a comparison. All records remain private to their owner, are
re-evaluated with the current TalentBridge rules, and require no new database
migration.

Each comparable dashboard history can also be downloaded as a plain-text
progress report. The report records the selected career and job, comparison
period, all four earliest-to-latest score changes, skills gained, skills no
longer matched, remaining gaps, and the evidence-use disclaimer. It contains a
summary only and does not export the private résumé or full job-description
text. No new database migration is required.

### Saved Progress Insight

Each comparable history also receives a plain-language progress interpretation.
TalentBridge classifies the history as Progress Detected, Mixed Progress, No
Measurable Change, Evidence Changed, or Needs Attention. It explains the score
direction and recommends the next truthful résumé-evidence step, prioritizing up
to three remaining required-skill gaps. The same interpretation is included in
the downloadable progress report. It describes changes in saved evidence only;
it does not verify training, proficiency, or an employer decision.

### Best Saved Resume Version

For each comparable career and job history, TalentBridge identifies the saved
résumé version with the strongest evidence under the current rules. The ranking
prioritizes the Evidence-Adjusted Requirement Score, then strong evidence,
required-skill match, semantic alignment, target-career match, fewer gaps, and
recency. The app shows the selected version's date, four scores, strongest
evidence, remaining gaps, and a truthful recommendation.

Users can load the selected analysis and its reusable résumé and job-description
inputs directly from the progress dashboard. The downloadable progress report
also records the best-version summary. This feature uses existing private saved
analyses, requires no database migration, and does not predict an employer
decision or guarantee an interview.

The dashboard can also download a Best-Version Application Plan. This private
input-safe summary records the selected version, all four scores, strongest
evidence, matched requirements, remaining gaps, and a truthful application
checklist. It deliberately excludes the résumé and full job-description text,
requires no database migration, and warns users never to invent evidence or
treat the plan as an employer decision.

### Private Data Management

Users can permanently delete their own saved analyses and resumes after an
explicit confirmation. Analysis deletion also removes its associated skill
progress, while resume deletion removes both the private Storage object and its
metadata. Saved job descriptions use the same explicit confirmation pattern.
Ownership filters and Supabase row-level security prevent one user from reading,
updating, or deleting another user's records.

### Resume Skill Analyzer

Users can paste resume text or upload a PDF resume. The app detects skills such as:

* Python
* SQL
* Power BI
* Machine Learning
* Artificial Intelligence
* Data Analysis
* Communication

The resume and job analyzers share one normalized skill taxonomy. It recognizes
common variants such as PowerBI, Power-BI, MS Excel, PostgreSQL, scikit-learn,
Azure/AWS, Docker, and RESTful APIs. Boundary-aware matching prevents partial
words such as `digital` or `capital` from being misclassified as Git or API
skills.

### Job Description Matching

Users can paste a job description. The app detects required job skills and compares them with the resume skills.

### Required vs. Preferred Skills

TalentBridge AI separates mandatory job skills from explicitly optional or
preferred qualifications. Phrases such as **preferred**, **nice to have**,
**optional**, **bonus**, and **a plus** place skills in a separate preferred
group. Required language and requirements/responsibilities sections remain in
the required group; when the same skill appears in both groups, required wins.

Only required skills affect the Job Description Match, semantic required-skill
alignment, readiness projection, application decision, and priority gaps.
Preferred evidence is displayed separately as present skills or opportunities,
so a missing bonus skill cannot unfairly reduce the candidate's match score.
Short job descriptions without explicit markers keep their prior behavior by
treating detected skills as required.

### Evidence Traceability

The results page traces every detected required and preferred job skill back to
the exact source wording used by the analyzer. For each skill, the traceability
table shows its classification, whether résumé evidence was found, the strongest
supporting résumé excerpt, and the relevant job-posting excerpt. When no résumé
support exists, the app explicitly reports **No supporting résumé excerpt
detected** instead of generating or assuming evidence.

Required skills use **Matched** or **Missing** status. Preferred skills remain
separate and use **Present** or **Opportunity**, so an optional qualification is
never presented as a mandatory gap. Excerpts demonstrate textual support only;
they do not verify proficiency, experience duration, or employer endorsement.

### Requirement Evidence Strength

For every required job skill, TalentBridge AI evaluates the quality of the
exact résumé excerpt identified by Evidence Traceability. It uses four cautious
levels:

* **Strong Evidence** — the excerpt combines practical action with a concrete
  task, deliverable, context, or outcome;
* **Moderate Evidence** — the excerpt includes action or experience context,
  but practical scope or results remain limited;
* **Mention Only** — the skill is listed without a supporting action, project,
  experience example, or outcome; and
* **Missing** — no supporting résumé excerpt was detected.

Preferred skills remain outside this required-evidence assessment. The panel
provides a truthful next step and does not alter Job Description Match,
Semantic Match, or Target Career Match. Evidence strength evaluates résumé
wording only and does not verify proficiency, experience duration, or employer
endorsement.

### Evidence-Adjusted Requirement Score

TalentBridge AI converts the required-skill evidence levels into a separate,
transparent evidence-quality score. **Strong Evidence** receives 100% weight,
**Moderate Evidence** 65%, **Mention Only** 25%, and **Missing** 0%. The score
is the average weight across required skills only; preferred qualifications are
excluded.

The results panel shows the weighting method, number of required skills,
earned evidence points, level-by-level breakdown, coverage status, and a
truthful next action. This score helps prevent a keyword-only mention from
being treated like demonstrated use. It does not change Job Description Match,
Semantic Match, or Target Career Match and is not an employer decision.

### Input Quality Guardrails

Before running an analysis, TalentBridge AI checks the résumé and job
description for basic completeness. It blocks inputs that are too short or that
appear to contain app/chat instructions instead of a real job posting. Brief or
low-skill inputs can still be used for testing, but the app displays a review
warning and shows word and detected-skill counts so users can judge result
quality.

### Analysis Confidence

Every completed comparison includes a separate **Analysis Confidence** rating:
**High**, **Moderate**, or **Low**. This rating measures how much evidence
supports the reliability of the analysis; it does not measure whether the
candidate is a strong match.

The confidence calculation uses résumé detail, job-posting detail, the number
of detected required skills, résumé skill evidence, and whether critical
requirements have resolved **Met** or **Missing** statuses instead of remaining
**Unclear**. Its transparent factor table, evidence limitations, and recommended
next step explain why a result received its rating. This prevents a 100% skill
match from appearing fully reliable when it was produced from only a few words
or a very small requirement sample.

### Job Match Score

The app calculates how closely a resume matches a job description.

Example:

```text
Job Match Score: 50%
```

### Actionable Match Summary

Immediately below the three match scores, the app translates the evidence into
a concise fit level, the candidate's top three matched strengths, the three
highest-priority gaps, and one truthful next action. The summary is career-aware
and explicitly presented as guidance rather than a hiring decision.

### Critical Requirements Check

TalentBridge AI separately evaluates explicit requirements that a skill-match
percentage can hide. It checks stated years of experience, seniority, degree
level, named certifications, and mandatory technologies against evidence in the
résumé. Each item is labeled **Met**, **Unclear**, or **Missing**. The check never
converts an unclear claim into proven experience and reminds users that a human
must verify uncertain evidence.

### Evidence-Based Application Decision

The results page combines the job-description skill match, semantic context,
and critical-requirement evidence into one cautious recommendation: **Strong
Match**, **Consider Applying**, **Improve Before Applying**, or **Insufficient
Information**. Missing seniority, experience, education, or certification
requirements are treated as stronger blockers than ordinary technology gaps.
The recommendation includes its evidence, one truthful next action, and a clear
statement that it is not an employer decision or interview guarantee.

### Evidence-Aware Decision Guardrail

TalentBridge AI prevents a high keyword match from automatically becoming a
**Strong Match** recommendation when the supporting evidence is incomplete. An
Evidence-Adjusted Requirement Score below 65% caps the recommendation at
**Consider Applying**; a score below 40% caps it at **Improve Before Applying**.
Low Analysis Confidence also prevents a **Strong Match** recommendation.

The guardrail can only make the application recommendation more cautious. It
never upgrades a recommendation and does not change Job Description Match,
Semantic Match, Target Career Match, or the Evidence-Adjusted Requirement
Score. The decision panel shows whether a guardrail changed the recommendation
and explains each limiting condition.

### Matched Skills

The app shows which skills appear in both the resume and the job description.

### Missing Skills

The app shows which job-required skills are missing from the resume.

### Personalized Course Plan

For each missing skill, the app generates a simple learning plan.

Example:

```text
Excel:
- Learn Excel formulas, tables, sorting, filtering, and pivot tables.
- Practice cleaning a messy spreadsheet dataset.
- Create one Excel dashboard and explain your findings.
```

### Portfolio Evidence Checklist

For job seekers, the app recommends portfolio evidence for missing skills.

Example:

```text
Build one small project that proves your ETL skill.
```

### HR Candidate Report

For HR / Recruiter Mode, the app generates a candidate report with:

* Candidate recommendation
* HR decision
* Job match score
* Candidate strengths
* Candidate skill gaps
* HR summary

Example:

```text
Candidate Recommendation: Train Before Interview
HR Decision: Recommend targeted training before final interview
```

### Training Center Learning Pathway

For Training Center Mode, the app turns missing skills into a weekly learning pathway.

Example:

```text
Week 1: Excel
Week 2: Statistics
Week 3: ETL
Week 4: Cloud
Week 5: Git
```

### Resume-Based Career Readiness

The app converts detected resume skills into estimated skill levels and compares them to the selected target career.

### Manual Skill Analyzer

Users can manually rate their skill levels using sliders.

### Downloadable Reports

The app supports downloadable text reports, including:

* Resume-based career report
* Manual career readiness report
* Full mode-based report for Job Seeker, HR / Recruiter, or Training Center Mode

## Advanced Workflow Features

TalentBridge AI now includes advanced features that make it more than a resume scanner.

### Candidate Progress Tracker

TalentBridge AI turns missing skills into a progress tracker. For each missing skill, the app creates:

* A learning task
* A portfolio evidence requirement
* A progress status

Example:

```text
Missing Skill: ETL
Learning Task: Build a small ETL pipeline that extracts, cleans, transforms, and saves data.
Portfolio Evidence: Upload a GitHub link showing the ETL pipeline.
Status: Not Started
```

This helps job seekers prove improvement instead of only reading recommendations.

### Readiness Improvement Score

The app estimates how much a candidate’s readiness can improve after completing the recommended training path.

Example:

```text
Current Job Match Score: 50%
Estimated Score After Training: 80%
Improvement Potential: +30%
Status Change: Train Before Interview → Interview Ready
```

This helps job seekers, recruiters, and training centers understand the value of completing the learning plan.

### Recruiter and Job Seeker Feedback Loop

TalentBridge AI is designed to connect job seekers, recruiters, and training centers.

The product flow is:

```text
Resume + Job Description
↓
Skill Gap Analysis
↓
Personalized Course Plan
↓
Portfolio Evidence
↓
Progress Tracker
↓
Improved Candidate Readiness
↓
Recruiter-Ready Report
```

This makes the app different from simple resume scanners. Instead of only saying what is missing, TalentBridge AI shows the user how to become ready.
### Recruiter Feedback Report Download

In HR / Recruiter Mode, recruiters can enter candidate feedback, choose a decision, recommend next steps, and download a recruiter feedback report.

This supports a clear recruiter-to-candidate feedback workflow.

### Portfolio Evidence Links

In Job Seeker Mode, candidates can paste portfolio, GitHub, or project links for each missing skill.

This helps candidates prove that they are improving instead of only receiving recommendations.

### Candidate Progress Status

For every missing skill, candidates can mark progress as:

- Not Started
- In Progress
- Completed

This turns the app into a career progress tracker.

### Progress Completion Score

TalentBridge AI calculates how much of the missing-skill pathway the candidate has completed.

Example:

```text
Completed Skills: 2 of 5
Progress Completion Score: 40%
```

### Semantic Job-Resume Matching

TalentBridge AI now compares resumes and job descriptions in two ways:

- **Job Match Score**: compares detected skills from the resume and job description.
- **Semantic Match Score**: combines normalized TF-IDF context similarity (35%)
  with required-skill alignment (65%). Common skill aliases are converted to the
  shared canonical taxonomy before comparison, and the app shows the score
  breakdown so the result is explainable.

This prevents a strong candidate from receiving an artificially tiny semantic
score only because the resume says `PostgreSQL`, `PowerBI`, or `AWS` while the
job posting says `SQL Server`, `Power-BI`, or `Azure`. If no known job skills are
detected, the app safely falls back to context similarity alone.

### Job Description Match vs. Target Career Match

The results clearly separate two different comparisons:

- **Job Description Match** measures detected résumé skills against the pasted
  job posting and changes when the posting or résumé changes.
- **Target Career Match** measures the résumé-derived profile against the
  selected career benchmark and updates automatically when the sidebar career
  changes.

This separation prevents a target-career selection from silently changing the
meaning of the score for a real pasted job description.

### Score Interpretation

The results page includes a **Why These Scores Differ** explanation for the
three public scores. It shows that Job Description Match counts required-skill
coverage, Semantic Match combines 65% required-skill alignment with 35%
résumé/job context similarity, and Target Career Match compares the résumé with
the broader selected-career benchmark. The panel identifies the main reason for
large score differences and provides one evidence-based next step without
treating any score as a hiring guarantee.

### Proof-Based Readiness Score

TalentBridge AI goes beyond resume matching by measuring whether a candidate can prove their skills with real evidence.

The Proof-Based Readiness Score combines:

- Job Match Score
- Semantic Match Score
- Portfolio Evidence Score
- Progress Completion Score

This helps job seekers, recruiters, and training centers understand not only whether a resume matches a job, but whether the candidate has real proof of readiness through projects, GitHub links, dashboards, reports, or portfolio evidence.
### HR Batch Resume Screening

TalentBridge AI can compare one job description against multiple candidate resumes and rank candidates by readiness.

The HR Batch Screening feature provides:

- Job Match Score
- Semantic Match Score
- Final Screening Score
- Matched Skills
- Missing Skills
- Candidate Recommendation
- Downloadable HR screening report

This helps recruiters quickly identify strong candidates, candidates who need training, and candidates who are not ready yet.
### Candidate Interview Readiness Report

TalentBridge AI generates an interview readiness decision for the top-ranked candidate after HR batch screening.

The report includes:

- Interview Readiness Score
- Final Decision
- Missing Skills
- Plain-English Summary
- Recommended Next Step

This helps HR teams decide whether to interview, train, request portfolio evidence, or reject a candidate.
### Skill Confidence Scoring

TalentBridge AI does not only detect whether a skill appears in a resume. It also evaluates the strength of the evidence behind that skill.

The app classifies detected skills as:

- **Strong Evidence**: the resume shows practical use, such as built, created, used, analyzed, or developed.
- **Medium Evidence**: the resume suggests some project or experience exposure.
- **Weak Evidence**: the resume only says learning, beginner, interested in, or basic exposure.

This helps job seekers understand which skills are truly proven and which skills need stronger portfolio evidence.
### HR Batch Screening with Skill Confidence Evidence

TalentBridge AI can screen multiple candidate resumes against one job description and rank candidates by readiness.

The HR batch screening report includes:

- Job Match Score
- Semantic Match Score
- Final Screening Score
- Matched Skills
- Missing Skills
- Strong Evidence Skills
- Weak Evidence Skills
- Candidate Recommendation
- Interview Readiness Report

This helps recruiters see not only which skills are listed in a resume, but also whether those skills are strongly proven or weakly mentioned.



### Dashboard-Style Layout

The app uses a tabbed dashboard layout:

* Resume & Job Match
* Career Readiness
* Product Vision

---

## Tools and Technologies

* Python
* Pandas
* Streamlit
* PyPDF2
* pathlib
* Rule-based AI logic
* Resume keyword extraction
* PDF text extraction
* Skill-gap analysis
* Job-description matching
* Career readiness scoring
* Report generation
* Git and GitHub
* Streamlit Cloud deployment

---

## Project Structure

```text
talentbridge-ai/
│
├── backend/
│   ├── auth_service.py
│   ├── career_engine.py
│   ├── job_description_storage_service.py
│   ├── persistence_service.py
│   ├── resume_storage_service.py
│   └── test_*.py
│
├── data/
│   └── career_profiles.csv
│
├── frontend/
│   └── app.py
├── supabase/
│   ├── schema.sql
│   ├── persistence.sql
│   ├── job_description_storage.sql
│   └── resume_storage.sql
│
├── notebooks/
│   └── 01_explore_dataset.py
│
├── models/
├── docs/
├── dashboard/
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run the Project

### 1. Clone or open the project folder

```powershell
cd C:\Users\nigus\OneDrive\Desktop\talentbridge-ai
```

### 2. Install required packages

```powershell
c:\python314\python.exe -m pip install -r requirements.txt
```

If installing manually:

```powershell
c:\python314\python.exe -m pip install pandas streamlit PyPDF2
```

### 3. Test the backend

```powershell
cd C:\Users\nigus\OneDrive\Desktop\talentbridge-ai\backend
c:\python314\python.exe test_job_matcher.py
```

### 4. Run the Streamlit app

```powershell
cd C:\Users\nigus\OneDrive\Desktop\talentbridge-ai\frontend
c:\python314\python.exe -m streamlit run app.py
```

### 5. Open the app

```text
http://localhost:8501
```

---

## Sample Resume Text for Testing

```text
I am a Data Analyst with experience in Python, SQL, Power BI, data analysis, dashboards, data cleaning, communication, and machine learning basics.
```

---

## Sample Job Description for Testing

```text
We are hiring a Data Analyst. The candidate should have strong SQL, Python, Power BI, Excel, data visualization, statistics, ETL, and stakeholder communication skills. Experience with Git and cloud platforms is a plus.
```

---

## Example Output

For a Data Analyst job match, the app may show:

```text
Job Match Score: 50%

Matched Skills:
- Python
- SQL
- Power BI
- Data Analysis
- Communication

Missing Skills:
- Excel
- Statistics
- ETL
- Cloud
- Git
```

In Job Seeker Mode, the app generates a personalized course plan and portfolio checklist.

In HR / Recruiter Mode, the app generates an HR candidate report.

In Training Center Mode, the app generates a weekly learning pathway.

---

## What I Learned

Through this project, I practiced:

* Building a Python backend
* Creating reusable functions
* Reading and analyzing datasets
* Detecting skills from resume text
* Extracting text from PDF resumes
* Comparing resumes with job descriptions
* Creating a rule-based AI recommendation system
* Generating personalized course plans
* Generating HR-style candidate reports
* Building a Streamlit web app
* Creating a dashboard-style layout
* Debugging Python indentation and import errors
* Organizing a project for GitHub and portfolio use
* Deploying an app using Streamlit Cloud

---
## Business Case Tab

TalentBridge AI includes a Business Case tab that explains the product as a real AI career readiness platform.

### Problem

Many job seekers do not know why they are not getting interviews. Recruiters may see missing skills, but candidates often do not receive a clear path to improve. Training centers also need a way to connect learning programs to real job requirements.

### Solution

TalentBridge AI compares resumes with job descriptions, identifies matched and missing skills, creates personalized learning paths, tracks candidate progress, collects portfolio evidence, and generates recruiter-ready reports.

### Target Users

- Job seekers who want to become interview-ready
- HR teams and recruiters who need candidate-job fit reports
- Training centers that want to build job-aligned learning pathways

### Product Workflow

```text
Resume + Job Description
↓
Job Match Score
↓
Missing Skills
↓
Personalized Learning Path
↓
Portfolio Evidence Links
↓
Progress Status
↓
Completion Score
↓
Recruiter Feedback Report
↓
Improved Candidate Readiness
```

### Explainable Career-Fit Ranking

After résumé skill detection, TalentBridge AI compares the estimated profile
with every supported career profile. It ranks AI Engineer, Data Analyst,
Machine Learning Engineer, and AI Education Specialist by current readiness,
then shows the best current fit and each career's remaining skill gaps.
The readiness result recalculates automatically whenever the user edits the
résumé or selects a different target career in the sidebar.

The ranking is a transparent readiness baseline, not a hiring decision or a
claim that a machine-learning model has been trained. A production ML career
prediction model requires a representative, labeled dataset and validation for
accuracy and bias before it should influence users.

### Evidence-Based Résumé Improvement Coach

For each skill required by the pasted job description, the coach separates:

- missing skills that should not be claimed without real evidence;
- matched skills that need stronger action, project, or outcome evidence; and
- skills already supported by strong résumé evidence.

It produces prioritized guidance and truthful bullet-writing prompts using the
structure **action + task/project + skill/tool + measurable outcome**. The app
does not generate fictional accomplishments and explicitly instructs users to
include only facts they can explain and prove.

## Future Improvements

The deployed MVP already includes authentication, private database and file
storage, HR batch screening, training-center workflows, progress tracking, and
semantic matching. Future work is intentionally limited to improvements that
require additional product research, data, or infrastructure:

* Evaluate skill extraction and scoring on a representative labeled dataset
* Add opt-in embedding models after privacy, cost, and bias evaluation
* Train and independently validate any future predictive model before use
* Complete independent accessibility, security, and usability reviews
* Add subscription billing only after product and legal requirements are defined
* Add external BI and RAG integrations only with explicit user data controls

### Phase 5B UI and Mobile Validation

The deployed interface includes responsive stacking for phone-sized screens,
scrollable navigation and result tables, visible keyboard focus, larger touch
targets, responsive typography, and reduced-motion support. The Beta Test Center
contains a **Mobile & Accessibility Check** with five repeatable checks for narrow
screens, keyboard navigation, 200% zoom, tables, and report downloads.

### Phase 5C Production Monitoring

The repository includes an hourly GitHub Actions uptime check for the public app
and Streamlit health endpoint. The Beta Test Center also contains a
**Production Health Check** for the Python runtime, required application
dependencies, and Supabase configuration. Its downloadable report and structured
events contain component status and numeric counts only; they do not inspect or
record résumé text, job descriptions, account details, or secret values.

### Phase 5D Demo Recording Studio

The Beta Test Center includes a **3-Minute Demo Studio** with seven timed scenes,
exact narration, on-screen actions, a five-step recording-readiness checklist,
and a downloadable script. The walkthrough tells the complete TalentBridge story
from reusable private inputs through explainable evidence, guarded application
guidance, personalized growth, and saved progress. Public recordings must use
fictional, public, or consented inputs and hide personal or account information.
The repository also includes the concise recording guide in
[`docs/DEMO_SCRIPT.md`](docs/DEMO_SCRIPT.md).

### Phase 5E MVP Launch Readiness

The Beta Test Center includes an **MVP Launch Readiness Gate** that combines six
release checks: role workflow, mobile and accessibility, production health,
public-demo setup, safety and privacy review, and release-evidence review. The
app displays each gate as Ready or Blocked and provides a downloadable,
privacy-safe launch report. The release checklist is documented in
[`docs/LAUNCH_CHECKLIST.md`](docs/LAUNCH_CHECKLIST.md).

---

## Resume Bullet Point

Built TalentBridge AI, an end-to-end AI career readiness and training web application using Python and Streamlit. Developed backend logic to analyze resumes, extract PDF text, detect skills, compare resumes with job descriptions, calculate job match scores, identify skill gaps, generate personalized course plans, create HR-style candidate reports, and produce downloadable reports for job seekers, recruiters, and training centers.

---

## Project Status

Current release: TalentBridge AI MVP — August 2026
Status: Production-ready portfolio MVP deployed on Streamlit Community Cloud
Live Demo: https://talentbridge-ai.streamlit.app/
