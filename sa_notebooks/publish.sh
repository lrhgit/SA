#!/bin/bash
set -x #echo on


from=.
to=~/git/uqsa_tutorials/

files=sensitivity_introduction
notebooks=

# notebooks
cp $from/$files.ipynb $to

# html
cp $from/$files.html $to
cp $from/._$files*.html $to



cd $to

git add *.html
git add ._*.html

git commit -am 'updates'
git push origin master

