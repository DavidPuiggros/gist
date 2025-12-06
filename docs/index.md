# How to Clone `gist`, Rename to `yoursolutionname`, and Push to a New Repository

## 1. Clone the Template Project Shallowly

```bash
git clone --depth=1 https://github.com/DavidPuiggros/gist.git yoursolutionname
cd yoursolutionname
rm -rf .git
```

- This clones the project without the full history.
- Deletes the `.git` folder to remove old Git history.

## 2. Replace All Internal References

```bash
grep -rl 'gist' . | xargs sed -i 's/gist/yoursolutionname/g'
```

- This searches and replaces all instances of `gist` inside the files.

## 3. Rename Any Files or Folders (If Needed)

If you have files or folders named `gist`, rename them manually:

```bash
mv src/gist src/yoursolutionname
```

Test the new application
```bash
uv pip install -e .
uv run pytest
```


## 4. Initialize a New Git Repository

```bash
git init
git add .
git commit -m "Initial commit from gist"
```

## 5. Push to the New Empty Repository

```bash
git remote add origin <YOUR_NEW_REPO_URL>
git push -u origin main
```

---

## Notes
- Replace `<YOUR_NEW_REPO_URL>` with the URL of your new Git repository.
- Double-check if the project uses special file patterns like `Basetemplate` (capital letter) and adapt the replacement if necessary.

---

> Tip: This process can easily be automated with a simple shell script if needed!

