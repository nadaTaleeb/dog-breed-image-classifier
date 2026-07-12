#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Classifies each image using the selected pre-trained CNN model,
# compares the classifier label with the pet label, and stores
# the classifier label and match result in the results dictionary.

from classifier import classifier


def classify_images(images_dir, results_dic, model):
    """
    Classify pet images using the selected CNN model, compare the predicted labels with the pet labels, and update the results
    dictionary with the classifier label and match result.
    """

    # Classify each image in the results dictionary
    for files in results_dic:
        pet = results_dic[files][0]
        path = images_dir + files

        # Get the classifier prediction
        clf_label = classifier(path, model)
        clf_label = clf_label.lower().strip()

        # Check whether the pet label matches the classifier label
        if pet in clf_label:
            is_match = 1
        else:
            is_match = 0

        # Add the classifier label and match result
        results_dic[files].extend([clf_label, is_match])