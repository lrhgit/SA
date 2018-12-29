# Peder Sather Grant Results

##  Mainstreaming Sensitivity Analysis And Uncertainty Auditing

### Jeroen van der Sluijs (Bergen), Andrea Saltelli (Bergen), Leif Rune Hellevik (NTNU), Philip B. Stark (Berkeley)

### 28 December 2018

We are grateful to the Peder Sather Fund for support, which has allowed us to develop
a serious collaboration regarding sensitivity analysis and uncertainty quantification,
with an emphasis on training the next generation of scientists and engineers
to use the tools routinely.

### Activities

1. Stark visited Bergen in April, 2018, to collaborate on instructional Jupyter notebooks for
sensitivity analysis and its mathematical and statistical foundations.

1. van der Sluijs, Hellevik, Saltelli, and Lo Piano (postdoc from Bergen/Barcelona)
visited Berkeley in September, 2018 to continue collaboration and give guest lectures on
sensitivity analysis, sensitivity auditing, and NUSAP in Statistics
159/259 (van der Sluijs, Saltelli). van der Sluijs gave the Neyman Lecture in the UCB
Statistics Department.

1. We created a set of Jupyter notebooks covering foundational mathematics and statistics
for sensitivity analysis and fundaments of sensitivity auditing. 
The notebooks, related presentations, and other materials will be available
here: https://github.com/pbstark/SA 
This repository exists, but the permissions are currently set to limit access while
we polish the materials.
We will happily grant access to The Peder Sather Center; please send the GitHub account
information so we can set that up.

1. We have co-authored a number of grant proposals and papers (listed below)
as a result of this collaboration.

### New research directions

We expect to continue to collaborate on the intersection of sensitivity analysis and 
statistics.
In particular, we are examining the use of sensitivity analysis for model selection and
variable selection.
(The 2018 paper by Becker et al., listed above, is a first attempt.) 
The core idea is to wrap the entire statistical modeling enterprise in a generalization of 
SA. 
This requires new measures of "variable importance" or "feature importance" 
to compare SA to more standard statistical methods,
and careful thought about the target of sensitivity.
For instance, the loss function might be some function of the predictions and the data, e.g., 
prediction mean-squared error, either in-sample (i.e., on the training data) 
or out-of-sample (i.e., on held-out test data), or a function that measures the
extent to which the procedure identifies the "correct" variables.

More generally, the SA framework makes it possible to study the stability of results to
"natural variation" (noise, the particular sample or cases included, etc.)
and "researcher variation" (choices including data cleaning, 
pre-transformations, the functional form of the model, smoothing, variable selection, etc.)

This framing involves a shift of perspective from
sampling "rows" (cases) with or without replacement 
(in addition to sampling/scrambling columns), 
rather than just sampling/scrambling "columns" (points at which observations are made). 
This could lead to a version of SA where the observed cases are thought of as a 
sample from some larger real or hypothetical population of cases---a "bootstrap" SA,
which could provide upper bounds on the generalizability of results.
Interesting questions about this approach include:

+ whether this would lead to faster convergence of the numerical 
approximation to the Sobol' index to the true theoretical value

+ whether it introduces bias into the estimation of the Sobol' index

+ the connections among this approach, more traditional statistical approaches, and
emerging approaches, such as Yu's "Estimation Stability" and ES-CV


### Publications related to Peder Sather funding

1. Becker, W., P. Paruolo, and A. Saltelli, 2018. Variable selection in regression
models using global sensitivity analysis, Submitted to _Journal of Applied Econometrics_.

1. F.E. Fossan, J. Sturdy, L.O. Mueller, A. Strand, A.R. Bråten, A. Jørgensen, R. Wiseth, 
and L.R. Hellevik, 2018. Uncertainty quantification
and sensitivity analysis for computational FFR estimation in stable coronary artery disease.
_Cardiovascular Engineering and Technology_ (to appear).

1. Lo Piano, S., A. Saltelli, and J. van der Sluijs, 2018.
Silver as a techno/biophysical constraint for a large-scale development of Solar Photovoltaics? 
Scenario-making to the year 2050 supported by experts engagement and global sensitivity analysis,
_Frontiers in Energy Research_ (in prep).

1. Lo Piano, S., D. Albrecht, S. Tarantola, F. Ferretti, and A. Saltelli, 2018.
A new sample-based algorithm to compute the total sensitivity index, under revision
for _Reliability Engineering and System Software_.

1.  Saltelli, A., and P.B. Stark, 2018. Fixing stats: social and cultural
issue, _Nature Correspondence__, 16 January, 
doi: 10.1038/d41586-018-00647-9, https://www.nature.com/articles/d41586-018-00647-9

1. Saltelli, A., 2018. Should statistics rescue mathematical modelling? ArXiv, 1712.06457
(This explicitly discusses "mainstreaming" SA.)

1. Saltelli, A., K. Aleksankina, W. Becker, P. Fennell, F. Ferretti,
N. Holst, L. Sushan, and Q. Wu, 2018. Why So Many Published Sensitivity Analyses
Are False. A Systematic Review of Sensitivity Analysis Practices, 
under revision for _Journal of Environmental Modelling and Software_.

1. Stark, P.B., and A. Saltelli, 2018. Cargo-cult Statistics and Scientific Crisis, _Significance_, 
_15_(4), 40--43. https://www.significancemagazine.com/593 (unfortunately, we failed to acknowledge
support in this article, but it was an outcome of the collaboration)

### Presentations and short courses related to the Peder Sather collaboration

1. Uncertainty quantification and sensitivity analysis for cardiovascular model predictions.
L.R. Hellevik. 8th World Congress of Biomechanics. Session: Modelling uncertainty and 
propagation of data for biomechanics systems 
11 July, 2018, Dublin, Ireland.

1. A Comparison of Variance-Based and Moment-Independent Sensitivity Analysis Approaches,
S. lo Piano. July 2018 at the 29th EURO Conference on Operational Research, Valencia, Spain. 

1. Short course on Numbers for Policy, Castelldefels, August 27--September 1, 2018. 
https://www.uib.no/en/svt/115575/numbers-policy-practical-problems-quantification.
A. Saltelli, S. Lo Piano and J. van der Sluijs were among the teachers. 
Presentations: http://www.andreasaltelli.eu/presentations. 
The course touched on sensitivity analysis, sensitivity auditing, NUSAP and the 
use of quantification in policy. 

1. S. Lo Piano, A new sample-based algorithm to compute the total sensitivity index. 
Annual meeting of the Réseau Mexico, Bordeaux, France (to be presented 13 November 2018).

1. Saltelli, A., Seminar at CERN Geneve, Excerpts on modelling,
7 June 2018.

1. Saltelli, A., An introduction to sensitivity analysis,
Summer School on Sensitivity Analysis – SAMO 2018 Ranco (Italy), 11--15 June 2018.

1. Saltelli, A., Sensitivity auditing, Workshop on critical appraisal of 
knowledge in environmental assessments, 
28 May 2018, European Environment Agency, Copenhagen.

1. Saltelli, A., Methods for responsible quantification, 
Course MNF990 Theory of Science and Ethics Bergen, Bergen, 17 September 2017.

1. Saltelli, A., Sensitivity analysis, Course MNF990 Theory of Science and Ethics Bergen, 
Bergen, 17 September 2017 .

1. Saltelli, A., Course Practical Problems in Quantification, Sensitivity Auditing,
16--17 May 2018, Dipartimento di Statistica, Informatica, e Applicazioni
Firenze. 

1. Saltelli, A., "Sensitivity Auditing", Seminar on Water scenario & modelling narratives. 
Moving towards Quality narratives in Water policy 26--27 February 2018, JRC, Ispra.

1. Saltelli, A., Lesson: Ethics of quantification. 
Course: Theory of Science and Ethics, for the PhD students from the Faculty of Science and 
Mathematics of Bergen University, 21 February 2018.

1. Saltelli, A., Lesson: Quantitative tools for responsible quantification. 
Course: Theory of Science and Ethics, for the PhD students from the Faculty 
of Science and Mathematics of Bergen University, 21 February 2018.

1. Saltelli, A., Ethics of quantification, PhD Course: Maintaining 
Scientific Integrity in Present Day Academic Reality, Utrecht, 30 January 2018.

1. Saltelli, A., Ethics of quantification, Course: "Theory of Science and Ethics" 
for the PhD students from the Faculty of Science and Mathematics 
at the University of Bergen, 13 September 2017.

1. Saltelli, A., Quantitative tools for responsible quantification, 
Course: "Theory of Science and Ethics" for the PhD students from the Faculty of 
Science and Mathematics at the University of Bergen, 14 September 2017.

1. Quantifying Uncertainty in Inferences in Physics and Astronomy. P.B. Stark. 
Kavli IPMU–Berkeley Symposium "Statistics, Physics and Astronomy,"
Kavli Institute for the Physics and Mathematics of the Universe,
Tokyo, Japan, 11--12 January 2018. 
Slides: https://www.stat.berkeley.edu/~stark/Seminars/uqKavli18.htm

1. Lectures on Foundations of Statistics and Inference. P.B. Stark. Tokyo-Berkeley
Data Science Boot-Up Camp, 9–19 July 2018, Graduate School of
Mathematical Sciences, University of Tokyo, 9--19 July 2018. (3 lectures)
Syllabus: https://github.com/pbstark/basicsKavli18/blob/master/kavliStat18.pdf

1. Statistical Modeling, Machine Learning, and Inference. P.B. Stark. Machine
Learning for Science Workshop, Lawrence Berkeley National Laboratory,
Berkeley, CA, 4--6 September 2018.
https://www.stat.berkeley.edu/~stark/Seminars/lbl-ml18.slides.html


### Proposals to other funders resulting from this collaboration

UNCOVER: Unraveling Controversy on Vexed Environmental Risks,
Norwegian Research Council 2018 FRIHUMSAM call category 
"Researcher Project". Currently under review, decision on funding expected begin of Dec 2018. 
Requested grant: 9 851 000 NOK  ($1,211,644 US).

SAPRACT, Sensitivity Analysis and related good practices in mathematical modelling, 
Norwegian Research Council (Forskerprosjekt - FRINATEK), 
Application ES617255, Project Number: 287531, 
the project involves Andrea Saltelli, Samulele Lo Piano, Philip Stark, Leif Rune Hellevik.  

COST action on sensitivity analysis, to be re-submitted by 30 November 2018, 
Sensitivity Analysis of Model Output, Acronym: SAMO 

Marie Sklodowska-Curie Action Proposal: Samuele Lo Piano, Standard European Fellowship, 
ENERGEIA - Analysis of the European energy policies in the making of the future.

