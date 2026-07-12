
# Displays a summary of the image classification results,
# including performance statistics and optionally prints
# incorrectly classified dogs and dog breeds.
def print_results(results_dic, results_stats_dic, model, print_incorrect_dogs = False, print_incorrect_breed = False):
    
    #Print the classification statistics and optionally displayincorrectly classified dogs and dog breeds.
    print("\n\nModel:", model.upper())
    print("N Images:", results_stats_dic['n_images'])
    print("N Dog Images:", results_stats_dic['n_dogs_img'])
    print("N Not-Dog Images:", results_stats_dic['n_notdogs_img'])

    # Print accuracy percentages
    print("\nPercentages:")
    
    for key in results_stats_dic:
        if key[0] == "p":
            print(key, results_stats_dic[key])

    # Print incorrectly classified dogs and non-dogs
    if print_incorrect_dogs and (results_stats_dic['n_correct_dogs'] + results_stats_dic['n_correct_notdogs']!= results_stats_dic['n_images']):
        print("\nIncorrect Dog/Not Dog:")
        for key in results_dic:
            if sum(results_dic[key][3:]) == 1:
                print("Real", results_dic[key][0],", Classifier ", results_dic[key][1])

    if print_incorrect_breed and ( results_stats_dic['n_correct_dogs'] != results_stats_dic['n_correct_breed']):
        print("\nIncorrect Breed:")
        for key in results_dic:
            if sum(results_dic[key][3:]) == 2 and results_dic[key][2] == 0:
                print("Real", results_dic[key][0]," , Classifier:", results_dic[key][1])
                
