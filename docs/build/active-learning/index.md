---
icon: fontawesome/solid/wand-magic-sparkles
# subtitle: Use AI/ML to learn linking rules
tags:
  - BeginnersTutorial
---

# Active Learning of Linking Rules

## Introduction

Active learning infuses expert knowledge and creates new relationships between properties of two datasets. We can learn new rules and refine existing rules.

## Usage

> Active learning is a special case of machine learning in which a learning algorithm interactively queries a user to label new data points with the desired outputs. [[wikipedia]](https://www.wikiwand.com/en/Active_learning_(machine_learning)#introduction)

In eccenca Corporate Memory we apply this approach to the process of learning a linking rule by interactively label records from the configured source and target dataset.
Labeling in this case means to indicate if the pair of resources (from source and target) should be connected with the configured property.
The labeling process creates reference links against which the linking rule can be created and further refined as more input is given by the user.

Our active (link) learning is a three step process:

1. It starts by define properties to compare between entities of the selected datasets.
2. We continue with the interactive labeling process where user feedback is asked, the golden record build and a rule (automatically) calculated and refined (as more reference links are entered)
3. Saving the learned rule and/or the reference links only

## Start the learning dialog

Link learning is a feature available on a link rule in a **Build** project.
See the [Lift data from tabular data such as CSV, XSLX or database tables](../../build/lift-data-from-tabular-data-such-as-csv-xslx-or-database-tables/index.md) tutorial to learn how to setup a project.
Use the **Create :eccenca-item-add-artefact:** button in your project and select **Linking** to create a new linking rule.
In the configuration dialog of your linking rule and setup source and target datasets as well as the linking property that should be yielded.
Start the learning dialog by clicking the “Learning” tab in the linking view.

The examples process below uses the **movies** example project which can be added to your workspace with the **:eccenca-item-add-artefact: Add "movies" example project** button to be found in the **:eccenca-application-useraccount:** user menu in the top right corner.

## Creating an automatic link rule

- Choose properties to compare.
    Select from the suggestions or search them by specifying property paths for both entities.

    ![Add suggestions panel with comparison suggestions for source and target paths](22.2-Suggestion.png){ class="bordered" }

!!! note

    Based on the dataset suggestions for comparison are produced.

## Add property paths for both entities

- Click on the Source path and select a path.

    ![Add property paths pair with the Source path suggestions](22.2-Sourcepath.png){ class="bordered" }

- Click on the Target path and select a corresponding path.

    ![Add property paths pair with the Target path suggestions](22.2-targetpath.png){ class="bordered" }

- Click on the :eccenca-item-add-artefact: icon to add the path pair to be examined in the learning algorithm.

    ![Add property paths pair with the add icon between both paths](22.2-plusicon.png){ class="bordered" }

    !!! success

        Step Result: Both entities' paths were added.

        ![Selected properties to compare entities with the added path pair](22.2-stepresult1.png){ class="bordered" }

- Click on :eccenca-item-remove: icon to remove the paths.

     ![Remove icon between the source and target path](22.2-delete.png){ class="bordered" }

- Click on Start learning.

    ![Start learning button above the selected properties to compare](22.2-startlearning.png){ class="bordered" }

    !!! note

        Clicking on the :material-star: icon uses the property value as the entity label, unselecting the :material-star: icon removes the property value from the entity label.
        Multiple properties can be starred to use them as a combined label.

        ![Reference feedback with the star icon not selected](22.2-star.png){ class="bordered" }

        ![Reference feedback with the star icon selected and the entity label in the headers](22.2-star1.png){ class="bordered" }

    !!! success

        Step Result: The comparison in both paths will be reflected as shown below.

        ![Reference feedback comparing a source entity with a target entity](22.2-string.png){ class="bordered" }

    Cross-check the similarity between the source and target path data with regards to the configured link property (`owl:sameAs` in this example).

    Decide for each pair of entities:

    - **:octicons-thumbsup-24: Confirm**: The source and target entity are the same, for example the titles match.
    - **Uncertain**: The titles differ slightly, for example by a spelling mistake, so the pair can be neither confirmed nor declined.
    - **:octicons-thumbsdown-24: Decline**: The source and target entity are different.

    After each decision, the next pair is shown.
    The decisions are listed under **Decision history & reference links**, with a thumbs-up icon for confirmed and a thumbs-down icon for declined pairs.
    Use **Confirmed only**, **Declined only**, **Certain** and **Uncertain** to filter the list.

    ![Decision history & reference links with confirmed and declined pairs and the filter buttons](decision-history.png){ class="bordered" }

- On the right side of the page click on the 3 dots, then click on show entity’s URI.

    ![Reference feedback menu with Show entity URIs](22.2-uri.png){ class="bordered" }

!!! success

    Step Result: It shows the link entity URIs along with rows numbers in both the dataset files.

    ![Reference link entity URIs dialog with the source and target entity URIs](22.2-reflinks.png){ class="bordered" }

- Click on Save based on our input confirm, uncertain and decline the link rule will get generated automatically and the score changes for these entities in the score bar.

![Compare resources with the Save button](22.2-save.png){ class="bordered" }

- Switch on **Save best learned rule**, then click **Save**.
  The dialog warns that the current linking rule will be overwritten.

![Save reference links and/or best learned rule dialog with Save best learned rule switched on](22.2-stepresult2.png){ class="bordered" }

!!! success

    The new automatically created linking rule based on the input training data consisting of confirmed, uncertain and declined links is shown below.
    It tokenize all the input values from the connected source path and compares the data with target paths.

    ![Learned linking rule in the linking rule editor](22.2-stepresult3.png){ class="bordered" }
