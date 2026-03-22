# GitHub Pages Deployment Guide

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository named `oncology-database` (or any name)
3. Make it **Public** (required for GitHub Pages)

## Step 2: Push Local Repository

```bash
# Add remote (replace USERNAME with your GitHub username)
git remote add origin https://github.com/USERNAME/oncology-database.git

# Push to GitHub
git push -u origin master
```

## Step 3: Enable GitHub Pages

1. Go to repository Settings → Pages
2. Source: Deploy from a branch
3. Branch: master / (root)
4. Click Save
5. Wait 1-2 minutes for deployment

## Step 4: Access Your Site

Your permanent URL will be:
**`https://USERNAME.github.io/oncology-database/`**

## File Structure

```
├── index.html              # Oncology homepage with treemap
├── breast-cancer/
│   └── index.html          # Breast cancer database
├── data.json               # Shared data files
├── drugs_data.json
└── README.md
```

## Custom Domain (Optional)

1. Add a `CNAME` file with your domain
2. Configure DNS in your domain provider
3. Enable HTTPS in GitHub Pages settings

## Updating Content

To add new cancer types:

```bash
# Create new directory
mkdir lung-cancer

# Add content
cp breast-cancer/index.html lung-cancer/index.html
# Edit lung-cancer/index.html with lung cancer data

# Update homepage links
# Edit index.html treemap data to link to ./lung-cancer/

# Commit and push
git add -A
git commit -m "Add Lung Cancer database"
git push
```

Done! Your site will be live at your GitHub Pages URL.