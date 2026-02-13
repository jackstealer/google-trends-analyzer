#!/bin/bash

echo "========================================"
echo "GitHub Repository Setup"
echo "========================================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed!"
    echo "Please install Git:"
    echo "  Mac: brew install git"
    echo "  Linux: sudo apt-get install git"
    exit 1
fi

echo "Git is installed!"
echo ""

# Initialize repository
echo "Step 1: Initializing Git repository..."
git init
echo ""

# Add all files
echo "Step 2: Adding files to Git..."
git add .
echo ""

# Create initial commit
echo "Step 3: Creating initial commit..."
git commit -m "Initial commit: Google Trends Analyzer with CLI and Web interface"
echo ""

# Rename branch to main
echo "Step 4: Renaming branch to main..."
git branch -M main
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Create a repository on GitHub.com"
echo "2. Run these commands:"
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/google-trends-analyzer.git"
echo "   git push -u origin main"
echo ""
echo "See GITHUB_SETUP.md for detailed instructions."
echo ""
