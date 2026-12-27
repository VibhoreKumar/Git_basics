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


types of merge->
1.fast-forward merge.(pointer mover direclty to last main branch,no commit board is created while performing this)
2.3-way merge.



to check if what branch i have merges-
git branch --merged

to check not merged->
git branch --nomerged


1. Fast-forward merge
Meaning: One branch moves ahead, and the other branch has no new changes.

Imagine:
1. Your main branch has commit C1.
2. You create a new branch called data-ingestion.
3. You write ingestion code and create C2.
4. You create another commit C3.
5. Meanwhile, nobody makes any changes to main.

Git simply moves the main pointer from C1 to C3.

No extra merge commit is required.

Real-life example: You completed the ingestion feature, and nobody else changed the main branch while you were working.




2. Three-way merge
Meaning: Both branches have made their own changes. Git needs to combine them.

Imagine:
1. main has commit C1.
2. Engineer 1 creates data-ingestion and adds C2.
3. Engineer 2 works on main and adds C3.
4. Now both branches have different changes.

Git looks at three things:
- C1: Where both branches started.
- C2: What ingestion developer changed.
- C3: What main branch developer changed.
Then Git creates a new merge commit C4.

Real-life example: One engineer develops ingestion while another engineer adds validation changes to the main branch. Both sets of changes need to be integrated.

If both engineers change the same lines in incompatible ways, Git asks you to resolve a merge conflict.





'''


