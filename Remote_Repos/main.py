'''
Remote Repo's->A remote repository is a Git repository hosted on a server, such as GitHub.
pros->
1.collaborator.
2.code backup at remote repos.




cons of local repos->
       LOCAL REPOSITORY
              |
       Work on your Mac
              |
       Commit your code
              |
       No push to remote
              |
       +----------------+
       | System Failure |
       +----------------+
              |
       Local commits may
          be lost

of Remote Repos->

       LOCAL REPOSITORY
              |
           Commit
              |
            Push
              |
       REMOTE REPOSITORY
           (GitHub)
              |
       +------+------+
       |             |
    Backup       Team Access
       |             |
  Recovery       Collaboration


1. What is GitHub?
GitHub is a cloud-based platform where developers store, manage, share, and collaborate on code using Git.

Easy difference:
- Git = Version control tool.
- GitHub = Online platform that hosts Git repositories.

github provides->
1.repos hosting.
2.collaboration.
3.pull request(getting a approval before merging your  code into remote repos).
4.code /change reviews.
5.issues.
6.branch management.
7.access control(can allow to contributor to modify or not ,delete or cant delete).
8.CI(CHANGES in code )/CD(contionous deployement on server) Intergrations->GitHub Actions.


Note-> For one Local repo there is only one remote repos (1:1 relationship).
but 1 remote repository can be in 3 to 4 local repository.


command to add remote repo->
1.git remote add origin link(https://)
2.to check remote ->git remote -v.

3. git push -u origin main(at time of 1st commit use this to make pointer at head branch )

4. git pull origin main  
to pull for the 1st time 


5. for cloning
git clone link(https://)





'''