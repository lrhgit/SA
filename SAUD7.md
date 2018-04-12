﻿﻿﻿﻿

# ﻿Sensitivity auditing 

## In brief
Sensitivity auditing includes and complements technical uncertainty and sensitivity analysis – to ensure the quality and relevance of model based inference. An uncertainty analysis tells how uncertain the model-based inference is. A well run sensitivity analysis identifies which among the input assumptions and uncertain factors is more important in driving the uncertainty in the model-based prediction. Sensitivity auditing is an extension of sensitivity analysis which is necessary when the model is used in a context of policy. Here the motivations of the modelling and the associated interests and power relationships become part of the analysis – especially when competing evidence is being proposed. 

## Questions addressed
What tools, practices, critical skills and processes of quality control are needed for models used at the science-governance interface to aid in the responsible development and use of models and indicators? How to judge the quality of models – including economic models – applied to the treatment of complex environmental issues? How to appraise the quality of a technical sensitivity analysis? How to test for hidden assumptions? How to identify amplification or underestimation of the known uncertainties? How to ensure model transparency? How to test that a model’s complexity is relevant to the issue and not a tool for obfuscation or displacement? How to check that the framing of an issue allows for alternative plausible and legitimate visions of what the problem is?  

 
## Overall context
A diligent sensitivity auditing would require a toolbox composed of uncertainty analysis, global sensitivity analysis, sensitivity auditing proper and quantitative storytelling. In the figure, we put in relation the steps of sensitivity auditing and quantitative storytelling with NUSAP described elsewhere in this notebook, and with a recent checklist for model quality put forward by Jakeman et al. 2006. Both the work of these authors and ours reflect a growing concern for the quality of the modelling practice – especially in relation with the discipline-specific arrangement of the modelling practice, whereby ‘modelling’ in nowhere taught as an independent discipline (Saltelli, 2017)

![scheme](./scheme.png) 


## Uncertainty analysis
Uncertainty analysis focuses on quantifying the uncertainty in model output. 
Uncertainty analysis is what all modelling activities should start from. Instead of being an a posteriori check of the modelling activity, a propagation of the uncertainties due to the uncertain input factors and assumptions should perhaps be the way a model is built (Saltelli, 2017). A good craftsman is naturally interested in monitoring the build-up of the uncertainty in the model-based inference/prediction as new processes are incorporated in the model, and by systematically running the model a set of times - as opposed to once - at the stage of model construction, this monitoring can be done orderly. Unfortunately what is seen is current practices is that - as computational resources available to modellers keep increasing - 
modellers naturally adapt by complexifying or just complicating their model so that the execution times remain 'important'.  

The consequence is that models are built whose relevance is unknown. A model whose uncertainty has not been tested could produce results which are close to the toss of a coin once one changes its input factors within plausible bounds. Scholars from various disciplines (hydrology, economics, PNS) have noted that a modeller might resort to ‘massaging’, e.g. arbitrarily reducing, the uncertainty in the input so as to avoid the situation where uncertainty in the output is too large.    



## Sensitivity analysis
Sensitivity analysis is the study of the relative importance of different uncertain input factors in determining the uncertainty in the model output.  


A global quantitative sensitivity analysis (see Saltelli et al., 2008 for a popular textbook) is the ideal complement to uncertainty analysis. In this kind of analysis all factors are varied simultaneously and the space of the input factors is explored systematically. Doing a sensitivity analysis moving only one factor at a time is close to useless – and non-conservative - as it does not explore the space of the input factors (Saltelli and Annoni, 2008). Varying one factor at a time even more than once corresponds to moving along mono-dimensional corridors which leave the space of the input factors largely unexplored. Additional these mono-dimensional trajectories of exploration do not activate synergy between factors (what statisticians call interactions) which can be critical instead in understanding model behaviour. Two factor may act synergistically to produce e.g. extreme values of the output of interest. 


A global sensitivity analysis tells the modeller which input factor or assumptions drives the uncertainty, and which is instead totally uninfluential. As discussed above this information may be precious even at the model building stage, but a fortiori  one might be interested in whether a model has undergone such a test before being used to make predictions.  

## Sensitivity auditing: a checklist
Scientific evidence presented for the analysis of – or in support to – a given policy may be conflictual and disputed. In upholding their peculiar knowledge claims, all sides in disputes may be guilty of inappropriate generalizations, hidden value judgements and misrepresentation of the other parties’ arguments. In these situations, a model-based assessment may be particularly vulnerable, e.g. to the choice of the model itself, to the institutional or industrial setting where the model was developed, and to the framing of the study.   


According to the tenets of post normal science [(PNS)](https://en.wikipedia.org/wiki/Post-normal_science), these tensions should not be resolved by discarding science, but by investing more in the analysis of the quality of the process on which the evidence has been constructed. This can be achieved by a process of ‘extended participation’, in which the investigation and analysis are open not only to experts from different disciplines and forms of scholarship, but also to the active participation of relevant and legitimate stakeholders. PNS offers among its tools sensitivity auditing (Saltelli et al., 2013; Saltelli & Funtowicz, 2014), which could be used to gauge the reliability, relevance and legitimacy of model-based inferences. 
Applying sensitivity auditing implies running through a checklist:

1. Rule 1: ‘Check against rhetorical use of mathematical modelling’; are results being over-interpreted?  Is the model being used ritually or rhetorically?  
1. Rule 2: ‘Adopt an “assumption hunting” attitude’; this would focus on unearthing possibly implicit assumptions. 
1. Rule 3: ‘Detect pseudo-science’; this asks whether uncertainty has been downplayed, as discussed above, in order to present results in a more favourable light. This rule can be referred to as GIGO, from garbage in – garbage out, or as detect pseudo-science (Funtowicz and Ravetz, 1990). 
1. Rule 4: ‘Find sensitive assumptions before these find you’; this is a reminder that before publishing results the analysis of sensitivity should be done and made accessible to researchers. 
1. Rule 5: ‘Aim for transparency’. This rule echoes present debates on open data, and of the need for a third party to be able to replicate a given analysis, see e.g. the Peer Reviewers' Openness Initiative (Morey et al., 2016) intended to discipline authors into providing complete access to the materials used in the preparation of articles, or the San Francisco declaration (http://www.ascb.org/dora/), as well as J.P.A. Ioannidis’s paper on ‘How to Make More Published Research True’ (2014). 
1. Rule 6: ‘Do the right sums’; the analysis should not solve the wrong problem – doing the right sums is more important than doing the sums right. This points to quantitative storytelling discussed below. In summary this rule is about asking whether the given quantification is not neglecting important alternatives ways to frame a given example.  
1. Rule 7: ‘Focus the analysis on the key question answered by the model, exploring holistically the entire space of the assumptions’. This rule is a reminder of good sensitivity analysis practice to run sensitivity analysis globally. Additionally, the object of the analysis should not be the model per se, but the inference of policy being supported by the model. Fragility of volatility are in fact not attributes of the model as such, but of the model as used to answer a particular question. An important implication of this rule is that a model cannot be audited for sensitivity once and for all, but needs to be re-audited in the context of each specific application of the model.    
This checklist may be seen to pose a burden on the analyst; however, when a scientific analysis is destined to inform an important policy process, it is reasonable to ask that methodological standards be set high. 


## Quantitative storytelling
Quantitative storytelling (QST) expands on rule 6 of sensitivity auditing by asking the question of ‘what to do’ in order to avoid that an issue is framed unilaterally.  

QST assumes that in an interconnected society more frameworks and worldviews are legitimately upheld by different constituencies and social actors. QST looks critically to models used in evidence-based policy (EBP). These are often in the form of risk analyses or cost benefit analyses, and necessarily focus on a single framing of the issue under consideration. In the logic of QST, the deepening of the analysis corresponding to a single view of what the problem is runs the risk of distracting from what could be alternative readings. 

Alternative frames (Ravetz, 1987; Rayner, 2012) may represent ‘uncomfortable knowledge’, which is removed from the policy discourse. Thus, extensive mathematical modelling in EBP to support a given policy may lead to a simplification of the available perceptions and generate - rather than resolve – controversies. The world ‘hypo-cognition’ has been used in the context of these instrumental use of frames (Lakoff et al., 2008; Lakoff, 2010). 

Under this critical viewpoint, mathematical models can be seen as a tool for ‘displacement’. Displacement occurs where a model becomes the end instead of the tool, e.g. when an institution chooses to monitor and manage the outcome of a model rather than what happens in reality (Rayner, 2012). Once exposed, the strategic use of hypo-cognition erodes the trust in the involved actors and institutions.

QST suggests acknowledging ignorance, as to work out ‘clumsy solutions’ (Rayner, 2012), which may accommodate unshared epistemological or ethical principles. This is in turn close to the PNS tenet of ‘working deliberatively within imperfections’ (van der Sluijs and Petersen, 2008), and to the exigence for a ‘rediscovery of ignorance’ (see preface to Pereira and Funtowicz, 2015).

QST also calls attention to the power relationships at play in the use of evidence. Saltelli and Giampietro (2017) suggest that our present approach to evidence-based policy, even in the more nuanced formulation of evidence-informed policy (Gluckman, 2014)– needs our urgent attention. Unavoidable asymmetries are generated by the fact that stronger players have access to better evidence, and can use it strategically (Boden and Epstein, 2006; Strassheim and Kettunen, 2014). The decline of pollinators challenge (Insectageddon, Mombiot, 2017) show that interest groups have more scope to capture regulators than the average citizen ad consumer. 

QST encourages an effort in the pre-analytic, pre-quantitative phase of the analysis to map a socially robust (i.e. inclusive of the interest of different stakeholders) universe of possible frames. 

Obviously, the medicine for a diseased evidence-based policy is not a prejudice- or superstition-based policy, but a more democratic and dialogic access to the provision of evidence – even in terms of agenda setting. For this a new institutional setting is needed. 

QST does not eschew the use quantitative tools altogether. It suggests instead to explore quantitatively multiple narratives, avoiding spurious accuracy and focusing on some salient features of the selected stories. Rather than attempting to amass evidence in support to a given reading or policy, or to optimise it with modelling, QST operates ‘via negativa’, i.e. it tries to test whether the said framing runs afoul of a quantitative or qualitative analytical check. Here QST borrows from system ecology and attempts to refute the frames if these violate constraints of (Giampietro et al., 2014): 

1. feasibility (can we afford a given policy in terms of external constraints, e.g. existing biophysical resources?), 
1. viability (can we afford it in the context of our internal constraints, governance, socioeconomic and technological arrangements?), and 
1. desirability (will the relevant constituency accept it?). 

While we shall see in the following section application of QST, perhaps the best application of the concept of QST is an old study of GMO-related perceptions (Marris, 2001) which has lost very little of its actuality since the ongoing GMO and pesticide debate. 
By direct interview and measurements of stakeholders’ expectation and worldviews, Marris and co-authors showed that the prevailing narrative of the reaction to GMO as a ‘food scare’ – i.e. as an issue of safety to consume GMO food – did not show up among the concerns raised by the interviewed citizens, which worried instead about who would benefit from these technologies, why were they introduced in the first place, and whether existing regulatory authorities would be up to the task of resisting regulatory capture from powerful industrial incumbents.


##What results can be expected from the sensitivity auditing toolbox? 
The toolbox provides Improved tools, practices, and the opportunity for developing critical skills and processes of quality control for responsible use of models and indicators, e.g. by allowing a reading of models and indicators so as to test them against spurious accuracy and unilateral framing of the analysis. This fosters parsimonious and transparent model representations, and allows testing and comparing policy options in terms of their feasibility, viability, and desirability while allowing for the uncertainties in the measures taken to represent these dimensions.  


In practice it is not always true that uncertainty prevents the taking of decision, and that uncertainty needs to be equated with low quality. An analysis with a careful appreciation of the uncertainties can still allow option to be compared effectively, and be hence considered as an analysis of good quality. 


## An application of sensitivity auditing: Mathematical modelling for the costing of action versus inaction in climate studies


### Introduction to the case. 

Most scientists are of the opinion that humanity is conducting a large-scale geophysical experiment with the planet by increasing the concentration of greenhouse gases. 
The thesis is essentially correct, and it has been presented by large sectors of the scientific communities as a scientific consensus concerning the policy solution of phasing out fossil fuels. In policy terms, the thesis has been successful, and has largely driven humanity’s policy agenda, as evidenced by the Paris Agreement of 2015.    
Still, reasonable minds can differ on the urgency or the feasibility of the strategy for mitigating global warming.  For discussion of feasibility see e.g. Vaclav Smil (2014).  This is one reason why observers on both sides of the “act now!” versus “wait and see” camps cannot agree on how to tame the doubt hounding both climate research and effective responses to the challenge (Revkin, 2017; Stephens, 2017). This is the issue where the ‘Uncertainty Monster’, to use a definition of Jeroen van der Sluijs (2005), dominates. 
It is possibly for this reason that, in order to win the battle of hearts and minds on the issue, economists have entered the fray bringing with them possibly well-intentioned instruments of quantification to show how convenient – and hence appropriate – urgent action is. Nicholas Stern’s book (Stern, 2015) on the subject is aptly titled “Why are we waiting? The logic, urgency, and promise of tackling climate change”. 
However, existing quantification of the cost of mitigating or adapting to climate change defy scientific rigour, and at times verge on the hilarious, were it not for the fact that considerable resources are invested in these exercises. In this application of sensitivity auditing we discuss why these quantifications should be regarded as highly speculative and not be taken as a justification for policy. 


### Analysis  / application of the tool


A first look at the uncertainty of the costing of climate change can be achieved using exclusively technical uncertainty and sensitivity analysis. This was attempted (Saltelli and d’Hombres, 2010) taking as a point of departure the so called “Stern Review”, a review of the economics of climate change commissioned by the UK government (2006).  The work by Saltelli and d’Hombres was a reaction to a dispute between the same Stern and William Nordhaus, an expert in cost benefit analyses of climate, who claimed (Nordhaus, 2007) to reach conclusions opposite to those of Stern by just adopting different discount factors. These are technical coefficients to account for the fact that future gains and losses should be discounted with regard to present ones (simplifying). 
In order to react to the criticism Stern extended his review with an annex to show how an uncertainty analysis would vindicate his position that the damage from climate change is large, thus justifying urgent action (Stern and Taylor, 2007).  
The technical re-analysis of Stern’s work by Saltelli and d’Hombres has shown that if all uncertainties are properly accounted for – taking Stern’s own uncertainty distributions – then the uncertainty in the cost of climate damage is so broad as to preclude any conclusion as to the urgency to act at the present time to counteract it, see Figure 8 below. 
 
The figure below rom Saltelli and d'Hombres 2010. The abscissa represents the damage expressed in loss of GDP points at year 2100 and the ordinate its probability distribution. Value of the abscissa close to one could be used to justify a wait and see attitude while values close e.g. to five or higher could be used to call for urgent action. As it stands the plot – generated using Stern own data – seem to suggest that we do not know.
Evidently the same critique applies to William Nordhaus who wishes to reach the opposite conclusion based on the same class of models. 
We were not the first to ‘discover’ the fragility of these analysis. Writing in 1994 Funtowicz and Ravetz did a similar analysis using NUSAP (see section 5.1) to deconstruct a cost estimate of the same Willem Nordhaus aimed – guess - to say that climate change would have had a modest impact.  


![Stern](./Stern.png)


As mentioned above the discussion on the economics of climate change was reinvigorated by Stern’s book (2015) and related article on Nature entitled “Economics: Current climate models are grossly misleading” – meaning by this that models in use were under-representing the risk. For this Stern called for better models to be used: dynamic stochastic computable general equilibrium (DSGE) models, and agent-based models (ABMs).
It may be recalled that DSGE models were in the eye of the storm for not having predicted the latest recession (Mirowski, 2013) so it has been somewhat surprising to see that they could illuminate us on the effects of climate change. One does not understand how both DSGE and agent-based models will cope with the ‘uncertainty monster’ better than the previous generation of models. The machinery of costing climate change reached the extreme when a team at Berkeley produced the “American Climate Prospectus: Economic Risks in the United States” (Rhodium Group, 2014) 
This was a study commissioned by the Risky Business Project, a non-profit group chaired by former New York mayor Michael Bloomberg, former U.S. Treasury Secretary Henry Paulson, and environmental philanthropist Tom Steyer. The report produced forecasts—at the level of individual counties in the U.S.—of energy costs and demand, labour supply, mortality, violent crime rates [sic], and real estate property prices up to the year 2100. As noted in Saltelli et al. (2015) the report presented the amount of computer power and data generated as evidence of the scientific legitimacy of the enterprise. Predicting crime rate at county level in 2100 can indeed be many things, but hardly a scientific activity. 



### Key outcomes and lessons learnt: 

In a correspondence published in Nature a group of six authors (Saltelli et al., 2016) noted that “Models that predict higher costs of climate change might make political intervention more palatable. But prescribing models that generate more precisely quantified estimates of a desired output is a political programme, not a scientific one. Responsible research requires responsible quantification and responsible acknowledgement of uncertainty”. While the position expressed in this letter might not be shared by all, and while understandably economists are part of the climatic debate, the experience we gained in these analyses suggest extreme caution in the use of economic argument of this nature to orient the debate into any possible direction. 


Climate change is a key topic in the public discourse and models for the costing of action versus inaction in addressing climate change are seen by many as a key ingredient of a policy action and advocacy for urgent action (Stern, 2015). These models are particularly vulnerable to deconstruction giving the difficulty to predict meaningfully both socioeconomic and ecological developments decades away from the present. While these studies may be seen as academically legitimate, and even useful for policy simulation, their use for policy formulation should be regarded as dubious.

Other applications of approaches which can be referred to QST are to the OECD-PISA study (Araújo et al., 2017, Saltelli, 2017), food security (Saltelli and Lo Piano, 2017), to the controversy surrouding the use of Golden Rice, a GMO crop (Saltelli et al, 2017), and to the The Ecological footprint of the Ecological Footprint Network.


## References


[Araújo, L., Saltelli, A., and Schnepf, S. V., 2017, Do PISA data justify PISA-based education policy? International Journal of Comparative Education and Development, Volume 19, Issue 1, p. 1-17.](https://www.emeraldinsight.com/doi/abs/10.1108/IJCED-12-2016-0023)




[Boden, R. and Epstein, D. (2006) ‘Managing the research imagination? Globalisation and research in higher education’, Globalisation, Societies and Education.  Routledge , 4(2), pp. 223–236.](https://www.tandfonline.com/doi/full/10.1080/14767720600752619?src=recsys)


[Giampietro, M., Aspinall, R. J., Ramos-Martin, J. and Bukkens, S. G. F. (2014) Resource Accounting for Sustainability Assessment: The Nexus between Energy, Food, Water and Land Use. Taylor & Francis (Routledge Explorations in Sustainability and Governance).](https://books.google.es/books?id=Vb6uAwAAQBAJ)

[Gluckman, P. (2014) Policy: The art of science advice to government, Nature, 507, 163-165.](https://www.nature.com/news/policy-the-art-of-science-advice-to-government-1.14838)

[Ioannidis, J. P. A., Forstman, B., Boutron, I., Yu, L. and Cook, J. (2014) ‘How to Make More Published Research True’, PLoS Medicine. Public Library of Science, 11(10), p. e1001747](http://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1001747)


[Kopp, R., D. Rasmussen, and M. Mastrandrea, “American Climate Prospectus: Economic Risks in the United States,” 2014.](https://gspp.berkeley.edu/research/working-paper-series/american-climate-prospectus-economic-risks-in-the-united-states)


[Lakoff, G. (2010) ‘Why it Matters How We Frame the Environment’, Environmental Communication.  Taylor & Francis Group , 4(1), pp. 70–81. doi: 10.1080/17524030903529749.](https://www.tandfonline.com/doi/abs/10.1080/17524030903529749)


[Lakoff, G., Dean, H. and Hazen, D. (2008) Don’t Think of an Elephant!: Know Your Values and Frame the Debate. Chelsea Green Publishing.](https://books.google.es/books?id=zbJ1oxHC9a0C)




[Marris, C. (2001) Final Report of the PABE research project funded by the Commission of European Communities.]( http://csec.lancs.ac.uk/archive/pabe/docs/pabe_finalreport.pdf)


[Mirowski, P., 2013, Never Let a Serious Crisis Go to Waste 275–286; Verso.](https://www.versobooks.com/books/1613-never-let-a-serious-crisis-go-to-waste)


[Monbiot G., 2017. Insectageddon: farming is more catastrophic than climate breakdown, The Guardian, October 20, 2017]( https://www.theguardian.com/commentisfree/2017/oct/20/insectageddon-farming-catastrophe-climate-breakdown-insect-populations
)

[Morey, R. D., Chambers, C. D., Etchells, P. J., Harris, C. R., Hoekstra, R., Lakens, D., Lewandowsky, S., Morey, C. C., Newman, D. P., Schönbrodt, F. D., Vanpaemel, W., Wagenmakers, E.-J. and Zwaan, R. A. (2016) ‘The Peer Reviewers’ Openness Initiative: incentivizing open research practices through peer review’, Royal Society Open Science, 3(1).](http://rsos.royalsocietypublishing.org/content/3/1/150547)

[Pereira, A. G. and Funtowicz, S. (2015) Science, Philosophy and Sustainability : the End of the Cartesian dream.](https://www.crcpress.com/Science-Philosophy-and-Sustainability-The-End-of-the-Cartesian-dream/Pereira-Funtowicz/p/book/9781138796409)


[Ravetz, J. R. (1987) ‘Usable Knowledge, Usable Ignorance’, Knowledge. SAGE Publications, 9(1), pp. 87–116.](http://journals.sagepub.com/doi/abs/10.1177/107554708700900104)


[Rayner, S. (2012) ‘Uncomfortable knowledge: the social construction of ignorance in science and environmental policy discourses’, Economy and Society.  Taylor & Francis Group , 41(1), pp. 107–125.](https://www.tandfonline.com/doi/abs/10.1080/03085147.2011.637335)


[Revkin, A., “There Are Lots of Climate Uncertainties. Let’s… — ProPublica,” 02-May-2017.](https://www.propublica.org/article/climate-change-uncertainties-bret-stephens-column)



[Saltelli, A., 2017, International PISA tests show how evidence-based policy can go wrong, The Conversation, June 12.](https://theconversation.com/international-pisa-tests-show-how-evidence-based-policy-can-go-wrong-77847)



[Saltelli, A., 2017, Does modelling need a Reformation? Ideas for a new grammar of modelling.](https://arxiv.org/abs/1712.06457)

[Saltelli, A. and Annoni, P. (2010) ‘How to avoid a perfunctory sensitivity analysis’, Environmental Modelling & Software, 25(12), pp. 1508–1517.](https://www.sciencedirect.com/science/article/pii/S1364815210001180)

[Saltelli, A. and d’Hombres, B. Sensitivity analysis didn’t help. A practitioner’s critique of the Stern review. Glob. Environ. Chang. 20, 298–302 (2010).](https://www.sciencedirect.com/science/article/pii/S0959378009001228) 

[Saltelli, A., and Giampietro, M. What is wrong with evidence-based policy, and how can it be improved? Futures, 91, 62-71 (2017).](https://www.sciencedirect.com/science/article/pii/S0016328717300472)

[Saltelli, A., Giampietro, M. & Gomiero, T. Forcing consensus is bad for science and society. The Conversation (2017).](https://theconversation.com/forcing-consensus-is-bad-for-science-and-society-77079)

[Saltelli, A. and Funtowicz, S., 2014, When all models are wrong: More stringent quality criteria are needed for models used at the science-policy interface, Issues in Science and Technology, vol. winter, pp. 79-85.](http://issues.org/30-2/andrea/)

[Saltelli, A., Funtowicz, S., 2017, What is science’s crisis really about? FUTURES, Volume 91, Pages 5-11.](https://www.sciencedirect.com/science/article/pii/S0016328717301969)

[Saltelli, A., Funtowicz, S., Giampietro, M., Sarewitz, D., Stark, P.B., van der Sluijs, J.P., 2016, Climate costing is politics not science, Nature, 14 April, 532, 177.](https://www.nature.com/articles/532177a)



[Giampietro, M., and Saltelli, A., 2014, Footprints to nowhere, Ecological Indicators, 46, 610–621.](https://www.sciencedirect.com/journal/ecological-indicators/vol/46)


[Alessandro Galli, Mario Giampietro, Steve Goldfinger, Elias Lazarus, David Lin, Andrea Saltelli, Matthis Wackernagel, Felix Müller, 2016, Questioning the ecological footprint , Ecological Indicators, 69, 224–232.](https://www.sciencedirect.com/science/article/pii/S1470160X16301844)



[Saltelli A, Guimarães Pereira A, van der Sluijs JP & Funtowicz S 2013, ‘What do I make of your Latinorum? Sensitivity auditing of mathematical modelling’, International Journal of Foresight and Innovation Policy, vol. 9, no. 2-4, pp. 213–234.](https://www.inderscienceonline.com/doi/abs/10.1504/IJFIP.2013.058610?journalCode=ijfip)

[Saltelli, A., and Lo Piano, S., 2017, Problematic quantifications: a critical appraisal of scenario making for a global ‘sustainable’ food production, Food Ethics, 1(2), p. 173–179.](https://link.springer.com/article/10.1007/s41055-017-0020-6)

Saltelli, A. ., Ratto, M. ., Andres, T. ., Campolongo, F. ., Cariboni, J. ., Gatelli, D. ., Saisana, M., and Tarantola, S. (2008) Global sensitivity analysis : the primer. John Wiley.

[Saltelli, A., Stark, P.B., Becker, W., and Stano, P., 2015, Climate Models as Economic Guides. Scientific Challenge or Quixotic Quest? Issues in Science and Technology (IST), Volume XXXI Issue 3, Spring 2015.](http://issues.org/31-3/climate-models-as-economic-guides-scientific-challenge-or-quixotic-quest/)


[Smil, V., 2014, A Global Transition to Renewable Energy Will Take Many Decades, Scientific American, January 2014, pp. 52-57.](https://www.scientificamerican.com/article/a-global-transition-to-renewable-energy-will-take-many-decades/)



[Stephens, B., “Climate of Complete Certainty,” New York Times, 28-Apr-2017.](https://www.nytimes.com/2017/04/28/opinion/climate-of-complete-certainty.html)






[Stern, N. H. (2015) Why are we waiting? The logic, urgency, and promise of tackling climate change. MIT Press.](https://mitpress.mit.edu/books/why-are-we-waiting) 


[Stern, N., “Stern Review final report - HM Treasury,” 2009.](http://webarchive.nationalarchives.gov.uk/20100407172811/http://www.hm-treasury.gov.uk/stern_review_report.htm)



[Stern, N., Taylor, C., 2007. Climate change: risk, ethics, and the Stern review. Science 317, 203–204](http://science.sciencemag.org/content/sci/317/5835/203.full.pdf?ck=nck)


[Strassheim, H. and Kettunen, P. (2014) ‘When does evidence-based policy turn into policy-based evidence? Configurations, contexts and mechanisms’, Evidence & Policy: A Journal of Research, Debate and Practice, 10(2), pp. 259–277.](http://www.ingentaconnect.com/search/article?option2=author&value2=Strassheim&freetype=unlimited&sortDescending=true&sortField=default&pageSize=10&index=5)


[van der Sluijs, J., “Uncertainty as a monster in the science-policy interface: four coping strategies.,” Water Sci. Technol., vol. 52, no. 6, pp. 87–92, 2005.](https://www.ncbi.nlm.nih.gov/pubmed/16304939)

[van der Sluijs, J. and Petersen, A. (2008) ‘Exploring the quality of evidence for complex and contested policy decisions’, Environmental Research Letters, 3(24008).](http://iopscience.iop.org/article/10.1088/1748-9326/3/2/024008)














