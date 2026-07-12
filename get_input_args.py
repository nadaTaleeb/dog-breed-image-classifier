#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Parses command-line arguments provided by the user,
# including the image directory, CNN model architecture,
# and the dog names file.

import argparse


def get_input_args():
    """
    Parse and return the command-line arguments required
    to run the image classification program.
    """

    # Create the argument parser
    my_parser = argparse.ArgumentParser()

    # Add command-line arguments
    my_parser.add_argument( '--dir', type=str, default='pet_images/', help='Path to the folder containing pet images.')
    my_parser.add_argument('--arch',type=str,default='vgg',help='CNN model architecture (resnet, alexnet, or vgg).')
    my_parser.add_argument('--dogfile',type=str,default='dognames.txt',help='Path to the file containing dog names.')
    
    return my_parser.parse_args()