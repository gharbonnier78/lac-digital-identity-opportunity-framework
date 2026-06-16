# Publish to GitHub

```bash
git init
git branch -M main
git add .
git commit -m "release: publish LAC digital identity opportunity framework v0.1.0"
git remote add origin https://github.com/gharbonnier78/lac-digital-identity-opportunity-framework.git
git push -u origin main
```

Create a release:

```bash
git tag -a v0.1.0 -m "LAC digital identity opportunity framework v0.1.0"
git push origin v0.1.0
```

Attach these release assets:

- `lac-digital-identity-opportunity-framework-v0.1.0.pdf`
- `lac-digital-identity-opportunity-framework-v0.1.0-github.zip`
- `lac-digital-identity-opportunity-framework-v0.1.0-arxiv-source.zip`
