+++
title = "NLP of Software Test Cases (2018)"
path = "career/sdp-cgi"
aliases = ["/work/sdp-cgi/"]
+++

> **Update from 2026:** Document was exported from Google Docs to Markdown. Document was modified to update with author's professional name and new email, other people's email addresses were removed, and the names of the CGI team members were omitted. The Google Drive folders it refers to are not public.

### An Extensive "README" for the 'Natural Language Processing of Software Test Cases' Project

## Introduction: Start Here. {#introduction-start-here}

The author of this document is Lynn Pepin, the lead of the 2017-2018 UConn Senior Design Team for the "Natural Language Processing of Software Test Cases" project.

The audience (you, presumably) is the new team taking on this project. It's not easy to be given a pile of code and documentation and then to be told, "Pick up where they left off." Hopefully, this document will make that process easier.

## Table of Contents: {#table-of-contents}
* [**Introduction: Start Here.**](#introduction-start-here)
* [**Table of Contents:**](#table-of-contents)
* [**Prerequisite knowledge**](#prerequisite-knowledge)
* [**People involved**](#people-involved)
  * [The UConn Team](#the-uconn-team)
  * [The CGI Team](#the-cgi-team)
* [**Google Drive Guide**](#google-drive-guide)
  * [The highlights](#the-highlights)
  * [A more in-depth tour](#a-more-in-depth-tour)
* [**The Project So Far: A Quick Overview**](#the-project-so-far-a-quick-overview)
  * [Objective](#objective)
  * [Approach](#approach)
  * [Step 1: Read input strings](#step-1-read-input-strings)
  * [Step 2: Prepare the input strings for neural network analysis](#step-2-prepare-the-input-strings-for-neural-network-analysis)
  * [Step 3: Classification via Neural Network](#step-3-classification-via-neural-network)
  * [Training](#training)
  * [How it needs to change](#how-it-needs-to-change)
  * [1\. "Chunkifying" is not reliable](#1-chunkifying-is-not-reliable)
  * [2\. We have no architecture for identification of parents (or for a lack of Object/Data)](#2-we-have-no-architecture-for-identification-of-parents-or-for-a-lack-of-object-data)
  * [3\. Feature selection and extraction](#3-feature-selection-and-extraction)
  * [4\. We cannot automatically import test cases](#4-we-cannot-automatically-import-test-cases)
  * [5\. We do not have any advice from field experts](#5-we-do-not-have-any-advice-from-field-experts)
  * [6\. IP Concerns](#6-ip-concerns)
  * [7\. Decision making / constant learning](#7-decision-making-constant-learning)
* [**Repository guide**](#repository-guide)

## Prerequisite knowledge {#prerequisite-knowledge}

This document presumes you're already familiar with CGI TestSavvyTM and the objectives of this project. There are also a number of things you should be familiar with, or that you should familiarize yourself with over the course of this project. Listed below, these are:

**Python3**: Python is a great language, and it's also the one we're using for this project.[^1] It's very expressive, so some features of Python might be weird to someone coming from C or Java. Be comfortable with Python3 and its documentation. **Ideally, there should be at least one person on the team already experienced with Python3.**

**Git:** We used Git for version control on the software. This was hosted on GitHub, as they offer [free private repositories for students](https://education.github.com/discount_requests/new). **There should be at least one person on the team already experienced with Git.**

**Unit testing:** Unit testing might be new to you. We use [Python's unittest module](https://docs.python.org/3/library/unittest.html) in our code to provide some sanity checks. Our unit tests are not as extensive as they should be and they don't provide anything close to 100% code coverage.

**Machine learning and neural networks:** If you've taken a machine learning or neural networks course, you're ahead of the curve\! There's a lot to read up on here. The "Living Document" (mentioned later) has some good learning resources that helped our team get up-to-speed.

**Natural Language Processing (NLP):** While new members to this project do not need experience with natural language processing, it is valuable to get up-to-speed with NLP and linguistic terminology, especially as it pertains to written language.

**Python libraries:** Throughout this project, we tried to avoid integrating too many third-party Python libraries into our code. The reasoning is that it's always harder to refactor your code if a library ever needs to be removed, and third-party libraries make your software stack more complicated. That said, a number of libraries are critical to this code. The following is a (non-exhaustive) list of some of the most critical libraries to our codebase:

**NumPy:** This is *the* high-performance scientific computing Python library. NumPy provides a number of math libraries, and offers efficient array/matrix math. It is commonly utilized by other Python libraries, and is basically unavoidable.

**Pandas:** This is a Python library for scientific computing and analysis, and provides the DataFrame object. We found this to be useful for our work.

**spaCy:** spaCy is a natural language processing (NLP) library for Python. Our problem is an NLP problem, and spaCy looked like the best NLP tool for the job.

**Keras:** Keras is a high level neural networks API that runs on top of other neural network frameworks (such as TensorFlow.) Keras was chosen as an easier-to-use and more-modular alternative to TensorFlow, which was especially good for our team (who all had zero deep-learning experience.)

All of these libraries provide very in-depth documentation.

## People involved {#people-involved}

A lot of people were involved with this project. In case some names come up, here is a list of people, and a short description of their respective responsibilities:

### The UConn Team {#the-uconn-team}

There was one faculty advisor (Swapna Gokhale) and there were four undergraduate software engineers (Kristian, Dylan, Lynn, Ian) from UConn. Please be advised: though these emails are provided, these individuals no longer work on the project and are not operating as consultants.

**Swapna Gokhale** \- Faculty advisor  
Professor Swapna Gokhale was our faculty advisor. She did not have a large role in the development side of the project, but did make assignments and helped getting in contact with the sponsor.

**Kristian Karanxha** \- FileIO  
Kristian Karanxha worked primarily on the file IO module.

**Dylan Muller** \- Preprocessing  
Dylan Muller worked primarily on the preprocessing module alongside Ian.

**Lynn Pepin** \- Group leader, Neural Network side  
<a href="&#109;&#97;&#105;&#108;&#116;&#111;&#58;&#108;&#121;&#110;&#110;&#64;&#108;&#121;&#110;&#110;&#100;&#111;&#116;&#112;&#121;&#46;&#100;&#101;&#118;">lynn<!---->&#64;<!---->lynndotpy<!---->&#46;<!---->dev</a>  
Lynn Pepin was the group leader for this project, and was primarily responsible for software engineering decisions and creating the neural network (Keras) architecture for this project.

**Ian Sajkowicz** \- Preprocessing  
Ian Sajkowicz worked primarily on the preprocessing module alongside Dylan.

### The CGI Team {#the-cgi-team}

*(Names omitted.)*  
The CGI Team provided advice and kept us on track with regular meetings. The aforementioned individuals from CGI were involved in these regular meetings and/or were members of the Slack channel we used to communicate. This is written assuming the reader is a member of the CGI team, or is in direct communication with the CGI Team, and so in-depth explanations of their roles are omitted.

## Google Drive Guide {#google-drive-guide}

We wrote a lot of things, and some of them became outdated. We didn't want to delete any of it, so you're left with a big bunch of *stuff*. Here's a guide to what's important and what's not\!

### The highlights {#the-highlights}

Here are the most important documents to consider:

* **Start Here:** The document you're reading right now\!  
* **Living Document:** This is another *really good document*. This was a collaborative document that our team worked on while building the project. It links to learning resources, technology documentation, and more. We hope it will be useful\!  
* **The Git repository:** Our source code is in a Git repository at https://github.com/lynnpepin/sdp-cgi. Your team should definitely have access to this repository\! A tour of the source code is provided later in this document.

### A more in-depth tour {#a-more-in-depth-tour}

Here is the guide to the 'Senior Design Project' Google Drive folder. Your team should have access to this folder\!

Files are in **bold**, folders are in ***italic bolds***, and descriptions are normal. Important items are underlined, and should be given attention.

* ***CGI Provides Resources***  
  * This folder is home to resources provided by CGI.  
  * **\*.xlsx**  
    * These are test case examples provided by CGI.  
  * **Natural Language Process .docx**  
    * This is the project abstract CGI gave us.  
* ***Old stuff***  
  * This contains all our files that are now expected to be irrelevant. You probably don't need to care about any of the files in the "Old stuff" folder.  
  * ***Ian's Stuff***  
    * This folder contains some notes Ian wrote while exploring how to write the noun-chunker and while exploring other NLP libraries.  
  * ***Meeting Notes***  
    * This contains partial meeting notes  
  * ***Poster Stuff***  
    * This folder contains the Senior Design Day poster and related content. You probably don't need to care about this folder.  
  * ***Senior Design Template***  
    * This folder contains content for our page in the UConn Senior Design book. You probably don't need to care about this folder.  
  * ***Specifications***  
    * This is an old folder where we kept software specifications. This is outdated; we use docstrings as our primary software documentation.  
  * **Feasibility Analysis / Approach Document**  
    * This was an old document we did as an assignment.  
  * **Document Outline**  
    * This was an outline for the document titled "Natural Language Processing of Software Test Cases."  
  * **Natural Language Processing of Software Test Cases**  
    * This was a document we wrote during the first semester, before we started coding. It was a UConn-imposed assignment. This document detailed our earlier plans, and it may be worth reading to better understand the project.  
  * ***Training Data***  
    * This contains an annotation of CGI's TestCases. Upon annotating and training, we realized that the preprocessing approach of *chunkifying* did not work properly.  
    * **test\_corpus.txt**  
      * A list of all test steps provided by CGI.  
    * **example\_training\_data.csv**  
      * A list of those test steps, after being converted to chunks using preprocess.py. \~1400 chunks.  
    * **training\_data\_annotation**  
      * This is the common file in which we are annotating tests, such that we can train the model. As of this document, this annotation is not complete.  
* ***Forced Training Data***  
  * This contains a 'Forced Test Corpus' and it's chunkified-and-annotated equivalent, 'Forced Annotated Data'. This was used to train the demo for demo day, using examples that were expected to be nicely chunkified by preprocessing.  
* ***Lynn's Stuff***  
  * These contains notes and writings from Lynn.  
  * ***Old Stuff***  
    * A number of old notes.  
    * ***Architectural Ideas***  
      * An (old) architectural plan that closely resembles the current prototype.  
  * **IP Issues**  
    * A UConn assignment about potential Intellectual Property legal issues for this project. This document is relevant, as there could be potential legal issues here.  
  * **Keras Tutorial**  
    * This is a document I wrote after I learned how to use Keras. It uses Keras to build a neural network to solve the trivial "Fizzbuzz" problem. I highly suggest this to be read by anybody who is going to be using Keras\!  
* **Living Document**  
  * Described Above\!  
* **\* Current State**  
  * Two files, FIle IO Current State, and Preprocessing Current State, describe the state of completion of two of fileIO.py and preprocessing.py, respectively.  
* **Start Here**  
  * This is the document you're reading\!

## The Project So Far: A Quick Overview {#the-project-so-far-a-quick-overview}

This section provides a quick overview of the project. The Approach section summarizes how our prototype meets parts of the objectives. The last section describes problems in our project and proposes changes to be explored.

### Objective {#objective}

This section assumes you are familiar with manual testing, what a test case is, and what a test step is. There are two natural language processing (NLP) goals with this project:

1. Automatically identify the location of test cases in a file, and extract test steps from that. (Test cases could be in any format. E.g. split across several excel cells, in a word document, etc.)  
2. Once the test steps have been identified, extract an (action, data, object, parent) tuple from that test step.

Most of our work so far has been towards meeting goal \#2, with a focus on the (action, data, object) part of the tuple. Our hope was to eventually expand this architecture to identify the parents as well.

### Approach {#approach}

We created a prototype that focused on meeting goal \#2, to extract the (action, data, object) tuple. (Note that the 'parent' section is omitted in this approach, to focus on the action,data,object parts of the tuple.) Here is a rough 3-step guide to how our prototype identifies the (action,data,object) tuple:

#### Step 1: Read input strings {#step-1-read-input-strings}

{{ <image src="/img/projects/sdp-cgi/image1.webp" position="left" /> }}

In the first step, we use functions from fileIO.py to read in a list of test step strings. Currently, fileIO.py does *not* automatically identify and extract these test steps from files with complicated formats.

Consider these three test steps as an example: "Enter Diamond into the username field.", "Enter Hunter2 into the password field.", "Click the log in button."

#### Step 2: Prepare the input strings for neural network analysis {#step-2-prepare-the-input-strings-for-neural-network-analysis}

{{ <image src="/img/projects/sdp-cgi/image2.webp" position="left" /> }}  
In this next step, we use preprocessing.py's "preprocess\_step()" function to extract a list of 'input vector's for our string. This input vector will be used in the neural network in step 3\. Each input vector corresponds to a 'chunk' in the string. This is a two-step process.

First, preprocessing.py 'chunkifies' the test step, using spaCy. The string "Enter Hunter2 into the password field" becomes four chunks: "Enter", "Hunter2", "into", "the password field". These chunks are represented as a 'doc', a type of object provided by spaCy.

Second, preprocessing.py extracts 'features' from each chunk. Features include the position of the chunk in the step, from 0 (beginning) to 1 (end), the part of speech of the chunk (an enumeration of size 19, mapped to 19 boolean values), and more. With all these features extracted, the end result is an input vector that is suitable as an input into a neural network.

#### Step 3: Classification via Neural Network {#step-3-classification-via-neural-network}

{{ <image src="/img/projects/sdp-cgi/image3.webp" position="left" /> }}

The input vector is fed into a trained neural network using Keras. (Training will be explained later.) The classification vector output is of size 4, with a float representing one of 4 possible classifications: Action, Data, Object, or none-of-the-above. (This should be expanded to include the Parent classification.)

This output vector rates how confident the neural network that a chunk belongs to a certain class. For example, the output vector corresponding to "Enter" may be (.82, .11, .02, .05), meaning it is very confident that "Enter" is an Action.

Combined with this for all the chunks in a step, a properly-trained neural network can identify the action/data/object tuple for a step with a high percentage of accuracy.

#### Training {#training}

Before reading this section, it's advisable that you learn a little bit about how neural networks learn. (We use *supervised learning*.) Training our neural network requires a number of important tasks to be completed:

1. **Gather a set of representative input samples.** This data set would be a large repository of test cases with test steps that are representative of the kind of data we want our neural network to work with. Biases in selecting our data set will make our neural network biased, making it less suitable to work in "the real world." **A large, representative input data set is important to create a model that works in 'the real world.'**

2. **Identify relevant features, and write extractors:** "Feature selection and extraction" is another important part of machine/deep learning design to read up on. As stated, we cannot feed raw text into our neural network and expect results; it expects numerical *features*. We want to extract these features (making heavy use of spaCy). Identifying what features are useful to extract is difficult, and require extractor functions to be written. We have written a few already. **The more relevant and more numerous features you have, the more nuanced decisions the model can make.**

3. **Annotate the training data.** Given the set of input test cases (strings), we want to use our preprocessing (chunkifier and feature extractors) to create a set of input data. This can be done automatically. The tedious part is then hand-annotating the expected output vector (the classification of None, Action, Data, or Object). Once annotated, we can train the model. **Annotating training data is straightforward but tedious, and mistakes here will diminish the accuracy of your model.**

4. **Set up the model.** There's a lot of decisions to be made when creating a model. (Reading up on deep learning model design and the Keras documentation is recommended.) With Keras, you must set up a number of input/hidden/output layers, their activation functions, and compile the learning process of the model. **The accuracy and speed of the model depends on the architecture and learning process.**

5. **Train the model.** Once the data is annotated, we can feed the input and expected output to the model. (Keras provides a model.fit() function that does this.) Using a lot of complicated linear-algebra based mathematics, the model does its best to learn the provided training data. This can take a lot of computation time. If steps 1-4 are performed adequately, then the model should be able to make worthwhile predictions. 

Please take the above with a grain of salt and note that *we are not machine/deep learning experts*. This field is rich and constantly changing. In fact, we've already identified a number of problems with our approach that is too late for us to change\! The next section describes problems we've identified, and how they might be fixed.

### How it needs to change {#how-it-needs-to-change}

As we proceeded with this project, we learned some parts of our approach were not perfect. It was too-late to change these without leaving our project in an unacceptable state for demo day. Here, we identify outstanding issues with out approach.

#### 1\. "Chunkifying" is not reliable {#1-chunkifying-is-not-reliable}

With our approach, we assuming spaCy can be used to properly identify and merge noun chunks. However, it makes a number of errors, such as considering "Click Label" to be a single chunk. This is problematic, because we want "Click" to be our action and "Label" to be our object, something not permissible with this current architecture.

| Chunk | Classification |
| :---- | :---- |
| Enter | Action |
| Hunter2 | Data |
| into | None |
| the password field. | Object |

*Current approach: Identify and classify chunks*

| Chunk | Classification |
| :---- | :---- |
| Click Label | *Cannot be classified correctly\!* |

*Current approach: Chunkify does not work properly, making annotation and classification impossible. One chunk cannot be split up programmatically.*

Consider also the situation where spaCy fails to properly unify multiple tokens into a chunk. Only one token can take on a classification, leading to this problem:

| Chunk | Classification |
| :---- | :---- |
| Enter | Action |
| Hunter2 | Data |
| into | None |
| the password | *Object* |
| field | *Object \- But we can only have one object\!* |

*Current approach: Chunkify does not work properly. Only one token can be classified as 'object'.*

What can we do? An alternative approach would be to cut out chunking, and instead classify a *span* of tokens as Action/Data/Object. SpaCy is a lot better at cutting up a string into tokens. The new approach would look very similar to the above:

| Chunk | Classification |
| :---- | :---- |
| Enter | Action |
| Hunter2 | Data |
| into | None |
| the | Object |
| password | Object |
| field | Object |

*Proposed approach: Cut document up into tokens, and identify Action/Data/Object as a span of tokens.*

Given the above, we can now identify "Enter" as the action, "Hunter2" as the data, and "the password field" as the object. This is a more complicated approach, and leaves the .(problematic) possibility for multiple objects/actions to be identified in a single step.

Still, abandoning chunking has the additional benefit of preserving data. When merging a span, spaCy destroys data about each token in the span. For example, "the password field" contains a determiner (the word "the"), and a noun chunk ("password field".) Here, "determiner" and "noun" are parts of speech. Yet, after chunkifying, the span "the password field" is considered to be just a "determiner".

#### 2\. We have no architecture for identification of parents (or for a lack of Object/Data) {#2-we-have-no-architecture-for-identification-of-parents-or-for-a-lack-of-object-data}

Identifying the "parent" of a test step is more complicated, because it could be given from a previous test step. Our current model uses a *convolutional neural network*, which contains no 'memory'. The architecture of this project could be expanded to replace the (convolutional) neural network that we use for classification with a *recurrent* neural network, which is able to retain a type of memory.

The design decisions that need to be made for training and using a recurrent neural network have not been heavily explored.

In addition, our current architecture fails to identify cases where there is no data (such as "Click the Button") or there is no object (such as "Enter your username"). 

#### 3\. Feature selection and extraction {#3-feature-selection-and-extraction}

Currently, we have identified a number of features we believe would be helpful, and written some feature extractors for some of them. Still, the more features we can extract from a piece of input data, the more complicated decisions we can make.

That said, we have not statistically analysed how useful/important each feature is. This is important, as some features might prove extraneous. Extraneous features make training slower and accuracy lower, and so should be pruned. There also may be features that would be useful that we have not identified.

#### 4\. We cannot automatically import test cases {#4-we-cannot-automatically-import-test-cases}

Goal \#1 requires we use natural language processing to automatically identify *where* the test cases are in a given, arbitrary file. The idea here is that different organizations use different formats to store their natural-language test cases, and even then, there are human errors and other inconsistencies within the file.

To meet goal \#1, the FileIO part must be expanded heavily. An approach here has not been explored by our team.

#### 5\. We do not have any advice from field experts {#5-we-do-not-have-any-advice-from-field-experts}

It is expected that this project would benefit immensely from having advice available from those experienced with deep-learning neural network design, natural language processing, and/or linguistics. All of the design decisions for the neural networks were made by undergraduates referring to documentation, YouTube videos, textbook excerpts, and StackExchange questions. 

#### 6\. IP Concerns {#6-ip-concerns}

A number of legal issues were identified (Google Drive folder \-\> Lynn's Stuff \-\> IP Issues.) It's possible that there might be some legal issues that would impede the commercialization of this project.

#### 7\. Decision making / constant learning {#7-decision-making-constant-learning}

We want the classifying model at the core of the network to learn as it goes, responding to user feedback about the accuracy of its classifications and becoming custom-fitted per organization. This is not currently supported by our prototype. A constantly-learning model could also fall to the 'catastrophic forgetting problem', where new data causes it to suddenly lose everything it learned prior.

## Repository guide {#repository-guide}

Our repository, previously hosted at the (private) GitHub repository https://github.com/lynnpepin/sdp-cgi, has a few files. These are discussed below:

* *fake\_training* folder  
  * The data in the 'training' folder (explained below) showed problems with the chunking approach. (These problems are explained in the section "[*'Chunkifying' is not reliable*](#1-chunkifying-is-not-reliable)".) So, a number of nice test cases were written for Senior Design Demo Day.  
  * *test\_corpus.txt*  
    * 'Nice' test steps, one per line. It is expected that these chunkify nice, despite the problems with chunkify.  
  * *x\_train.csv*  
    * Raw training input data for the neural network, in a .CSV file. This was generated by preprocessing each step in test\_corpus.txt.  
  * *xfull.csv*  
    * The same file as x\_train.csv, but with the text of the chunk coresponding with the row attached.  
  * *t\_train.csv*  
    * Raw training output data for the neural network, in a .CSV file.  
* *test\_files* folder  
  * Files used in the *test\_fileIO.py* unittests.  
* *training* folder  
  * A folder of training data used for the model. After preprocessing this data, it was revealed that chunkifying was too erroneous to be used. **The training content in this folder is provided for completeness, but should not be used to train the model.**  
  * *example\_training\_data.csv*  
    * The result of chunkifying "test\_corpus.txt" (see below).  
  * *test\_corpus.txt*  
    * Test steps, acquired from tests provided by CGI.  
  * *x\_train.csv*  
    * Raw training input data for the neural network, in a .CSV file. This was generated by preprocessing each step in test\_corpus.txt.  
  * *y\_train.csv*  
    * Raw training input data for the neural network, in a .CSV file.  
* README.md  
  * A mostly empty file that points to this document\!  
* *demo.py*  
  * The code used for Senior Design Demo day, this is the frontend to our client. It imports code from our earlier demo, prototype\_main.py.  
  * It's a simple string-evaluation loop.  
* *prototype\_main.py*  
  * A CLI for the prototype. This imports code from fileIO.py, preprocess.py, and model\_abstraction.py.  
  * The command-line arguments are actually run in a loop from inside the Python script.  
  * This was created to show examples of training and using the model.   
  * The \_process() function assumes that chunkifying works correctly, and that only a single chunk can be associated with each of the three "action", "data", "object" classes.  
* *fileIO.py*  
  * This is used to import test steps (as strings) from a file.  
  * This is incomplete, as it does not automatically import test cases from files as desired (i.e. for “.xlsx” files, the cells must be specified).  
  * See the document "File IO Current State" for more information.  
* *preprocess.py*  
  * This is used to process the test step string using spaCy for Natural Language Processing, chunkify the step, and extract features from each chunk.  
  * Currently, this is lacking a number of feature extractors, and this needs to be reworked *not* to utilize chunking.  
  * See the document "Preprocessing Current Status" in the Google Drive for more information.  
* *model\_abstraction.py*  
  * This is meant to provide an abstraction over the Keras neural network, so that other developers (who do not know how to use Keras or transform their data) can play with neural networks.  
  * However, it is in an incomplete state. It only provides a method, SDPModel().\_create\_model(), that creates a Keras Sequential model object.  
  * Incomplete functions are documented, but not implemented.  
  * An accompanying *database\_layer.py* was going to be created, to make it easy to store test data. It would interoperate with *model\_abstraction*, such that a model could be retrained on the entire database.  
* *\*.h5*  
  * .h5 files are our neural networks. There are a number of them:  
    * *dummy.h5* \- An entirely untrained neural network. Guesses classifications at random.  
    * *empty\_model.h5* \- A model that was created during the demo call, and is no longer used.  
    * *m.h5* \- A dummy model that we use ad-hoc for training, testing, probing, etc.  
    * *forced\_trained\_model.h5* \- A model trained on the /fake\_training training data, and used for demo day.  
    * *trained\_model.h5* \- A model trained on the /training training data, that proved to be unusable.  
* *test\_\*.py*  
  * Unit tests for *fileIO.py*, *model\_abstraction.py*, *preprocess.py*, and *prototype\_main.py*.

[^1]:  We chose Python3 for a few reasons. First of all, we identified spaCy and Keras as being the best libraries to use, and they're Python libraries. Second, our team was all comfortable with Python, despite it's quirks. Third, it's portable, and we expect no OS-specific quirks for our project.
