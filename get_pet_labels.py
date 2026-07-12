#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Extracts pet labels from image filenames and stores them
# in a results dictionary for later image classification.

# Imports python modules
from os import listdir
def get_pet_labels(image_dir):
    """
    Extract pet labels from image filenames and store them in a results dictionary.
    
    """
    # Replace None with the results_dic dictionary that you created with this function
    results_dic = {}
    files = listdir(image_dir)
    for f in files:
        to_lower = f.lower()
        word = to_lower.split("_")
        pet_label = ""
        for w in word:
            if w.isalpha():
                pet_label += w + " "
        pet_label = pet_label.strip()
        if f not in results_dic:
            results_dic[f] = [pet_label]
    return results_dic
