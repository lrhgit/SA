
# Mainstreaming Sensitivity Analysis and Uncertainty Auditing

<!-- AUTHOR: Samuele lo Piano -->
<!-- AUTHOR: Leif Rune Hellevik -->
<!-- AUTHOR: Andrea Saltelli -->
<!-- AUTHOR: Philip B. Stark  -->
<!-- AUTHOR: Jeroen Van der Sluijs -->

**Samuele Lo Piano**, **Leif Rune Hellevik**, **Andrea Saltelli**, **Philip B. Stark**, **Jeroen Van der Sluijs**

In this git we have collected a number of notebooks aiming at introducing you to the application of uncertainty quantification and sensitivity analysis (UQSA).

Below you find a hyperlinked overview which will take you to the various subtopics we have found to be useful in UQSA organised by tematic area: Sensitivity Analysis, Sensitivity Auditing, NUSAP and new approaches to embedd sensitivity analysis into statistics.

## <a name='sensitivity_analysis'></a>Sensitivity analysis

[Sensitivity analysis](#sensitivity_analysis) starting concepts and applications to the field of biomechanics can be found in [this collection of notebooks](https://github.com/lrhgit/uqsa_tutorials) and in the [book of Saltelli et al 2008](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470725184). Statistical preliminaries can be found [here](https://github.com/lrhgit/uqsa_tutorials/blob/master/preliminaries.ipynb) along with a [pratical introduction](https://github.com/lrhgit/uqsa_tutorials/blob/master/exercises.ipynb), the [comparision of the global and local approach](https://github.com/lrhgit/uqsa_tutorials/blob/master/local_vs_global.ipynb) and the computations required to calculate [high order indices](https://github.com/lrhgit/uqsa_tutorials/blob/master/sensitivity_higher_order.ipynb). The features of the [Monte Carlo approach](https://github.com/lrhgit/uqsa_tutorials/blob/master/monte_carlo.ipynb) along with the [polynomial chaos expansion](https://github.com/lrhgit/uqsa_tutorials/blob/master/introduction_gpc.ipynb) are then presented along with an application to the [Ishigami test function](https://github.com/lrhgit/uqsa_tutorials/blob/master/ishigami_example.ipynb). [An application to the field of biomechanics](https://github.com/lrhgit/uqsa_tutorials/blob/master/wall_models.ipynb) along with [interactive exercises](https://github.com/lrhgit/uqsa_tutorials/blob/master/exercises.ipynb) are the final components of this notebooks collection.

### New notebooks on sensitivity analysis

 The notebooks developed in this series aim at presenting further tools useful to modelers and practitioners from the quantitative-assessment field. Specifically, the use of the [Sobol sequence](https://github.com/pbstark/SA/blob/master/New_notebooks/sobol_interactive.ipynb) can be fundamental in case of computationally demanding models. This feature can be appreciated by testing the convergence pace of the Sobol sequence against a purely random approach with a [series of test functions](https://github.com/pbstark/SA/blob/master/New_notebooks/testfunctions3.ipynb) reproducing additive, non-additive and higher-order-interaction models. The [G function](https://www.sciencedirect.com/science/article/pii/S0010465509003087) can help to clarify this distinction by tuning the value of the additive constant in the model. The same base function is typically used by practitioners from the field to benchmark the performance of different approaches as illustrated for the [variance-based estimator](https://www.sciencedirect.com/science/article/pii/S0010465509003087) against the polynomial chaos approach. Finally, a real world case study is presented by addressing whether [silver could constrain large scale development of solar photovoltaics](https://github.com/pbstark/SA/blob/master/New_notebooks/silver2.ipynb).

* [Sobol sequence](https://github.com/pbstark/SA/blob/master/New_notebooks/sobol_interactive.ipynb)

* [Test functions for testing convergence pace](https://github.com/pbstark/SA/blob/master/New_notebooks/testfunctions3.ipynb)

* [Comparison of the polynomial chaos and variance-based estimator approaches](https://github.com/pbstark/SA/blob/master/New_notebooks/interactive_g_function2.ipynb)

* [Silver as a potential constraint to large-scale development of photovoltaics](https://github.com/pbstark/SA/blob/master/New_notebooks/silver2.ipynb)

## Sensitivity Auditing

The approach is an enhancement of sensitivity analysis to the normative aspects of the modelling activity. A thorough description of the approach with a series of examples can be found [here](sensitivity_auditing.ipynb).

* Reference to the study of the Rhodium group

## Uncertainty and quality in science for policy

[In this notebook](WebResources.ipynb), the reader can find useful web-resources on this topic. A Python-based [interactive tool for the visualization of the NUSAP (Numeral Unit Spread Assessment Pedigree) approach](Interactive_plot.ipynb) has been also developed in this notebooks' collection.

## Embedding Sensitivity Analysis into Statistics

* Scrambling rows, scrambling columns w/ or w/o resampling
* Case study for model selection/feature importance/variable importance: comparison of SA against 'traditional' approaches from statistics

## Acknowledgements

This collection of notebooks were developed with financial support from the
[Peder Sather Center for Advanced Study](http://sathercenter.berkeley.edu)