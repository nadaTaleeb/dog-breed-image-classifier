#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Description:
# Main program that classifies pet images using a pre-trained CNN model, compares the predictions with the true labels extracted
# from image filenames, calculates performance statistics, and prints the final results.

from time import time

from src.get_input_args import get_input_args
from src.get_pet_labels import get_pet_labels
from src.classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from src.calculates_results_stats import calculates_results_stats
from src.print_results import print_results


def main():
    # Measure total program runtime
    start_time = time()

    # Read command-line arguments
    in_arg = get_input_args()

    # Extract pet labels from image filenames
    results = get_pet_labels(in_arg.dir)

    # Classify images using the selected CNN model
    classify_images(in_arg.dir, results, in_arg.arch)

    # Determine whether labels represent dogs
    adjust_results4_isadog(results, in_arg.dogfile)

    # Calculate classification statistics
    results_stats = calculates_results_stats(results)

    # Print final results
    print_results(results, results_stats, in_arg.arch, True, True)

    # Calculate total runtime
    end_time = time()
    tot_time = end_time - start_time

    print("\n** Total Elapsed Runtime:",str(int(tot_time / 3600))+ ":"+ str(int((tot_time % 3600) / 60))+ ":"+ str(int((tot_time % 3600) % 60)))


if __name__ == "__main__":
    main()