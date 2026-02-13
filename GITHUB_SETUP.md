# 🚀 GitHub Repository Setup Guide

Complete step-by-step guide to create and push your repository to GitHub.

## 📋 Prerequisites

- Git installed on your computer
- GitHub account created
- Project files ready

## 🔧 Step 1: Install Git (if not installed)

### Windows
Download from [git-scm.com](https://git-scm.com/download/win)

### Mac
```bash
brew install git
```

### Linux
```bash
sudo apt-get install git  # Ubuntu/Debian
sudo yum install git      # CentOS/RHEL
```

## 🎯 Step 2: Configure Git

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email
git config --global user.email "your.email@example.com"

# Verify configuration
git config --list
```

## 📁 Step 3: Initialize Local Repository

Open terminal in your project folder:

```bash
# Navigate to project directory
cd "C:\Users\ATUL\Desktop\GITHUB\Google Search Analysis with Python"

# Initialize git repository
git init

# Check status
git status
```

## 📝 Step 4: Create .gitignore (if not exists)

The `.gitignore` file is already created. Verify it includes:

```
__pycache__/
*.pyc
data/*.csv
outputs/*.png
.env
venv/
```

## ➕ Step 5: Add Files to Git

```bash
# Add all files
git add .

# Or add specific files
git add main.py app.py requirements.txt README.md

# Check what will be committed
git status
```

## 💾 Step 6: Create First Commit

```bash
# Commit with message
git commit -m "Initial commit: Google Trends Analyzer with CLI and Web interface"

# Verify commit
git log
```

## 🌐 Step 7: Create GitHub Repository

### Option A: Via GitHub Website

1. Go to [github.com](https://github.com)
2. Click "+" → "New repository"
3. Repository name: `google-trends-analyzer`
4. Description: `Professional Google Trends analysis with CLI and Web interface`
5. Choose Public or Private
6. **DO NOT** initialize with README (we already have one)
7. Click "Create repository"

### Option B: Via GitHub CLI

```bash
# Install GitHub CLI first
# Windows: winget install GitHub.cli
# Mac: brew install gh

# Login
gh auth login

# Create repository
gh repo create google-trends-analyzer --public --source=. --remote=origin
```

## 🔗 Step 8: Connect Local to GitHub

After creating the repository on GitHub, you'll see commands. Use these:

```bash
# Add remote origin
git remote add origin https://github.com/YOUR_USERNAME/google-trends-analyzer.git

# Verify remote
git remote -v

# Rename branch to main (if needed)
git branch -M main
```

## 🚀 Step 9: Push to GitHub

```bash
# Push to GitHub
git push -u origin main

# Enter GitHub credentials if prompted
```

## ✅ Step 10: Verify Upload

1. Go to your GitHub repository
2. Refresh the page
3. You should see all your files!

## 📊 Step 11: Add Repository Details

On GitHub repository page:

1. Click "About" ⚙️ (top right)
2. Add description: `Professional Google Trends Analyzer with CLI and Streamlit Web Dashboard`
3. Add topics: `python`, `google-trends`, `data-analysis`, `streamlit`, `visualization`
4. Add website: Your deployed URL (if any)
5. Save changes

## 🎨 Step 12: Customize Repository

### Add Repository Image

1. Create a banner image (1280x640px)
2. Upload to repository
3. Reference in README

### Enable GitHub Pages (Optional)

1. Go to Settings → Pages
2. Select branch: main
3. Select folder: /docs or root
4. Save

### Add Shields/Badges

Already included in README_GITHUB.md:
- Python version
- License
- Status
- Dependencies

## 🔄 Step 13: Future Updates

### Making Changes

```bash
# Make changes to files

# Check what changed
git status
git diff

# Add changes
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### Creating Branches

```bash
# Create new branch
git checkout -b feature/new-feature

# Make changes and commit

# Push branch
git push origin feature/new-feature

# Create Pull Request on GitHub
```

## 🏷️ Step 14: Create Release

### Via GitHub Website

1. Go to "Releases" → "Create a new release"
2. Tag version: `v1.0.0`
3. Release title: `Version 1.0.0 - Initial Release`
4. Description: List features and changes
5. Attach files if needed
6. Click "Publish release"

### Via Git Tags

```bash
# Create tag
git tag -a v1.0.0 -m "Version 1.0.0 - Initial Release"

# Push tag
git push origin v1.0.0
```

## 📚 Step 15: Update README

Replace `README.md` with `README_GITHUB.md`:

```bash
# Backup current README
mv README.md README_OLD.md

# Use GitHub README
mv README_GITHUB.md README.md

# Commit
git add README.md
git commit -m "Update README for GitHub"
git push origin main
```

## 🎯 Quick Command Reference

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/google-trends-analyzer.git

# Check status
git status

# Add files
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main

# Pull latest changes
git pull origin main

# View history
git log --oneline

# Create branch
git checkout -b branch-name

# Switch branch
git checkout main

# Merge branch
git merge branch-name

# Delete branch
git branch -d branch-name
```

## 🐛 Troubleshooting

### Authentication Failed

```bash
# Use Personal Access Token instead of password
# Generate at: GitHub → Settings → Developer settings → Personal access tokens

# Or use SSH
ssh-keygen -t ed25519 -C "your.email@example.com"
# Add SSH key to GitHub
```

### Large Files Error

```bash
# Remove large files from git
git rm --cached large-file.csv

# Add to .gitignore
echo "large-file.csv" >> .gitignore

# Commit
git commit -m "Remove large file"
```

### Merge Conflicts

```bash
# Pull latest changes
git pull origin main

# Resolve conflicts in files
# Look for <<<<<<< HEAD markers

# After resolving
git add .
git commit -m "Resolve merge conflicts"
git push origin main
```

## ✨ Best Practices

1. **Commit Often** - Small, focused commits
2. **Write Clear Messages** - Describe what and why
3. **Use Branches** - For new features
4. **Pull Before Push** - Stay updated
5. **Review Changes** - Before committing
6. **Use .gitignore** - Don't commit sensitive data
7. **Tag Releases** - Version your releases
8. **Write Documentation** - Keep README updated

## 🎉 Success!

Your repository is now on GitHub! 

**Repository URL**: `https://github.com/YOUR_USERNAME/google-trends-analyzer`

### Next Steps:

1. ⭐ Star your own repository
2. 📝 Add detailed documentation
3. 🚀 Deploy to Streamlit Cloud
4. 📢 Share with community
5. 🤝 Accept contributions

---

**Need help?** Check [GitHub Docs](https://docs.github.com) or open an issue.
