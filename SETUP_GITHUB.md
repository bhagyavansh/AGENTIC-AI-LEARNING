# GitHub Setup Instructions

## Initial Setup (One-time)

### 1. Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `agentic-ai-learning` (or your preferred name)
3. Make it Public (recommended for learning portfolio)
4. Don't initialize with README (we already have one)
5. Click "Create repository"

### 2. Connect Local Repository to GitHub
Run these commands in your terminal:

```bash
# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/agentic-ai-learning.git

# Push to GitHub
git push -u origin master
```

### 3. Update GitHub Credentials (if needed)
If you're asked for credentials:
- Use your GitHub Personal Access Token (not password)
- Create token at: https://github.com/settings/tokens
- Select "repo" permissions

## Daily Workflow

### When you add new projects:

#### Option 1: Using the update script (Recommended)
```bash
update_github.bat "Added Day 5 - Advanced agent patterns"
```

#### Option 2: Manual commands
```bash
git add .
git commit -m "Your commit message"
git push
```

## Best Practices

### Commit Messages
- Be descriptive: "Added Day 5 - Advanced agent patterns"
- Include day number and main topics
- Reference specific files if needed

### When to Update
- After completing each day's learning
- After adding significant new features
- After fixing bugs or improvements
- At least once per learning session

### File Organization
- Keep each day's projects in separate folders
- Use descriptive filenames
- Update README.md with new content
- Add comments in your code explaining key concepts

## Troubleshooting

### "Remote origin already exists"
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/agentic-ai-learning.git
```

### "Push rejected"
```bash
git pull origin master --rebase
git push
```

### "Nothing to commit"
- This means you haven't made any changes since last update
- Make sure you've added new files or modified existing ones

## Next Steps

1. Complete the initial setup above
2. Test with your first push
3. Use the update script regularly as you learn
4. Update README.md when you add major new content
