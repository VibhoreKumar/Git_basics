'''
Git branch->a branch is a movable pointer to a sequence of commits that allows us to work independently without disturbing another line of development.

simple words-> branch is an independent workspace/history where we can develop a feature without direclty changing the main project .

command to create new branch ->
1.git branch feature/data-ext.
git branch feature(then branch name ) feature used is not compulsary
2.to switch ->
git checkout branch name 
/
git switch branch_name

3. to roll back to main 
git checkout main 

and if we have to create new branch and switch both in one command->
git switch -c feature/data-trans



--> for mergeing
git merge branch name 
run this from main branch

note -> if we dont merge our branch with main branch then changes to file will be in separate branch .



'''