# SA
Repo for Peder Sather collaboration on Sensitivity Auditing, including educational
materials.

Software in this repository is licensed under the MIT license.

Manuscripts, documentation, and other materials are licensed CC-BY-ND.

## Development process

First time:
Go to https://github.com/pbstark/SA and click "fork" to create your own copy

Clone the project to your local computer:

> git clone git@github.com:your-username/SA.git

Add the upstream repository:

> git remote add upstream git@github.com:pbstark/SA.git

Now, you have remote repositories named:

- upstream, the SA repository
- origin, your personal fork

Develop your contribution:

Pull the latest changes from upstream:

> git checkout master

> git pull upstream master

Create a branch for the feature you want to work on. 
Since the branch name will appear in the merge message, use a mnemonic name such as 
"fix-sobol-sample-bug":

> git checkout -b fix-sobol-sample-bug

Commit locally as you progress (git add and git commit). Use mnemonic codes
in your commit message: 

- BUG : bug fix
- RFT : refactoring
- ENH : new feature or extended functionality
- BKW : addresses backward-compatibility
- OPT : optimization
- BRK : breaks something and/or tests fail
- DOC: for all kinds of documentation related commits
- TST : for adding or changing tests
- DAT : for adding or changing data files
- STY : style changes, such as whitespace changes that should not alter the functioning
-
> git add *

> git commit -m "BUG: fixed bug in Sobol sampling"

To submit your contribution:

Push your changes back to your fork on GitHub:

> git push origin fix-sobol-sample-bug

Go to github.com/pbstark/SA. Your new branch will show up with a green Pull Request button - click it.


