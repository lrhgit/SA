#!/bin/sh
set -x # display shell commands prior to execution
#name=chaospy_tut
#name=sensitivity_introduction_with_regression
#name=preliminaries
#name=chaospy_wk_tut
#name=sensitivity_higher_order
#name=sensitivity_introduction_interactive
#name=local_vs_global
name=sobol_interactive
#name=sobol_interactive_tmp
#name=monte_carlo
#name=introduction_gpc
#name=wall_models
#name=exercises.do.txt
#name=index.do.txt

if [ $# -ge 1 ]; then
  FOR_SLIDES=$1
else
  FOR_SLIDES=any
fi
opt="FOR_SLIDES=$FOR_SLIDES"


#opt=$opt," SOLUTION=YES"

wrap=$name

# doconce format html $wrap --html_style=bootstrap_bluegray --examples_as_exercises --html_links_in_new_window --device=screen  --html_figure_hrule=none --html_DOCTYPE --encoding=utf-8
# doconce split_html $wrap.html --pagination --nav_button=top+bottom


#doconce format ipynb $wrap --ipynb_admon=quote
doconce format ipynb $wrap --ipynb_admon=hrule $opt --without_solutions

#exit

# Wise to run latex now and then to get error messages in equations
# (will lead to display errors in MathJax anyway...)
# doconce format pdflatex $wrap --device=paper --encoding=utf-8 $opt
# doconce ptex2tex $wrap envir=Verbatim  # very simple code envir

# pdflatex $wrap
# bibtex $wrap
# pdflatex $wrap
# pdflatex $wrap

#--urlcheck
#--section_numbering=on (problem with example as exercises)
# --html_bootstrap_navbar=off turns off the navigation bar
