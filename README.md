# Machine learning roadmap

Start with one question. Can four measurements of a flower predict its species better than a guess based on the most common class? Run the example, then use the study path to understand each decision it makes.

[First experiment](#first-experiment) · [Study path](#study-path) · [Specializations](#specializations) · [Resource library](#resource-library)

## First experiment

The [Iris example](examples/iris.py) uses a [dataset bundled with scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html). It needs no account, GPU or data download. Use Python 3.12 and run the commands for your platform from the repository root.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe examples/iris.py
```

**macOS or Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python examples/iris.py
```

The experiment runs offline once the dependencies are installed. It prints accuracy for a baseline and a decision tree, followed by a confusion matrix. Each row represents the true species and each column represents a prediction.

1. Check how often a classifier that always picks the most frequent training class is right. The three classes tie in the training set. Each has 10 of the 30 test flowers, so a constant guess gets one in three right.
2. Find the nonzero values outside the diagonal. Which two species did the tree confuse, and in which directions? Each mistake changes accuracy by about 3.3 percentage points.
3. For a follow-up experiment, compare tree depths of 1, 2 and 4 using cross-validation on the training data. Keep the test set out of model selection. Use it only for the final comparison. See [common mistakes in model evaluation](https://scikit-learn.org/stable/common_pitfalls.html).

## Study path

Start at the first checkpoint you cannot yet do. Pick one resource in each row and put the result in a notebook or script.

| Topic | Start here | Checkpoint |
| --- | --- | --- |
| Python | [Python tutorial](https://docs.python.org/3/tutorial/) | Write a function that counts observations by species. |
| Arrays and tables | [NumPy basics](https://numpy.org/doc/stable/user/absolute_beginners.html) and [pandas tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html) | Report the shape, missing values and average measurements for each class. |
| Mathematics | [MIT linear algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/), [matrices](https://www.khanacademy.org/math/algebra-home/alg-matrices), [probability](https://www.khanacademy.org/math/statistics-probability) and [calculus](https://www.khanacademy.org/math/differential-calculus) | Explain a feature vector, the class proportions and the meaning of a slope. |
| Visualization | [Matplotlib](https://matplotlib.org/stable/index.html), [seaborn](https://seaborn.pydata.org/tutorial.html) or [Plotly](https://plotly.com/python/) | Plot two measurements, color the points by species and explain where they overlap. |
| Modeling | [scikit-learn guide](https://scikit-learn.org/stable/getting_started.html), [Andrew Ng’s specialization](https://www.coursera.org/specializations/machine-learning-introduction) or [An Introduction to Statistical Learning](https://www.statlearning.com/) | Explain the baseline, train a second model and report what changed. |
| Independent project | [OpenML](https://www.openml.org/search?type=data&sort=runs&status=active) or [Kaggle datasets](https://www.kaggle.com/datasets) | Choose a dataset with permission to reuse it. Document the target, split, metric, baseline and one failure case. |

## Specializations

Choose a track once you can explain your baseline and reproduce your results. The links mix courses, books and documentation. Check enrollment terms before signing up.

- **Deep learning** — Start with [fast.ai](https://course.fast.ai/), the [Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning) or [NYU’s PyTorch course](https://atcold.github.io/pytorch-Deep-Learning/). Follow one framework’s tutorials, such as [PyTorch](https://pytorch.org/tutorials/), [TensorFlow](https://www.tensorflow.org/tutorials) or [fastai](https://docs.fast.ai/).
- **Computer vision** — Pair [Stanford CS231n](https://cs231n.stanford.edu/) with the [OpenCV](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html) or [Pillow](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html) tutorials. Compare the effects of resizing and cropping on your inputs.
- **Language** — Try [Stanford CS224N](https://web.stanford.edu/class/cs224n/), [spaCy](https://course.spacy.io/en/) or [NLTK](https://www.nltk.org/). Inspect examples where tokenization changes your results.
- **Graphs** — Use [Stanford CS224W](https://web.stanford.edu/class/cs224w/) to explore how links between examples affect a prediction.
- **Reinforcement learning** — Work through [Berkeley CS285](https://rail.eecs.berkeley.edu/deeprlcourse/). Describe the states, actions and reward before training an agent.

## Resource library

### Books and code

- [Pattern Recognition and Machine Learning](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) by Christopher Bishop
- [Hands-On Machine Learning notebooks](https://github.com/ageron/handson-ml3) by Aurélien Géron
- [Deep Learning](https://www.deeplearningbook.org/) by Ian Goodfellow, Yoshua Bengio and Aaron Courville
- [Deep Learning with Python](https://www.manning.com/books/deep-learning-with-python-third-edition) by François Chollet and Matthew Watson
- [Dive into Deep Learning](https://d2l.ai/)

### Practice and research

- Compare your work with a published baseline on [Kaggle](https://www.kaggle.com/) or browse [ML Contests](https://mlcontests.com/).
- Find a paper on [arXiv](https://arxiv.org/). Reproduce one figure or table and record any differences in data, compute or evaluation.
- Read an illustrated explanation in [Distill](https://distill.pub/) or [Lil’Log](https://lilianweng.github.io/). Write down a claim you could test on a small dataset.

### Videos and newsletters

- **Math and intuition** — [StatQuest](https://www.youtube.com/c/joshstarmer), [3Blue1Brown](https://www.youtube.com/c/3blue1brown).
- **Implementation** — [Krish Naik](https://www.youtube.com/user/krishnaik06), [Daniel Bourke](https://www.youtube.com/channel/UCr8O8l5cCX85Oem1d18EezQ), [Aladdin Persson](https://www.youtube.com/c/AladdinPersson), [DigitalSreeni](https://www.youtube.com/c/DigitalSreeni/), [deeplizard](https://www.youtube.com/c/deeplizard).
- **Lectures and discussions** — [DeepLearning.AI](https://www.youtube.com/c/Deeplearningai), [TensorFlow](https://www.youtube.com/c/TensorFlow), [Yannic Kilcher](https://www.youtube.com/c/YannicKilcher), [Henry AI Labs](https://www.youtube.com/channel/UCHB9VepY6kYvZjj0Bgxnpbw), [What’s AI](https://www.youtube.com/c/WhatsAI), [Lex Fridman](https://www.youtube.com/c/lexfridman).
- **Newsletters** — [The Batch](https://read.deeplearning.ai/the-batch/), [What’s AI](https://www.louisbouchard.ai/newsletter/).

## Credits

This guide builds on the original resource collection by Shanmukha Sainath. See the [MIT license](LICENSE). To suggest a resource, include the topic, a direct link and an exercise it helps a learner complete.
