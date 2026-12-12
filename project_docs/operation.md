# git
```bash
git checkout main # start from the main
git pull origin main # download the main files

git status # check what u changed

git checkout -b docs/added_md # create a new branch

git add . 
git commit -m "..."
git push -u origin docs/added_md # push the branch to the origin
```

Pull request, merge

## git download

```bash
git pull origin main # download files from main
```

## git delete

```bash
git branch -d origin docs/added_md # immediate detete when merged, very important
```

# pyhton

python -m uvicorn api:app -- reload