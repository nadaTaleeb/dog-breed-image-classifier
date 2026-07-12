
def adjust_results4_isadog(results_dic, dogfile):
    
    """
    Update the results dictionary by identifying whether the pet image
    label and the classifier label are dog breeds based on the
    dog names provided in the input file.
    
    """
    dog_dic = {}

    # Read all dog names into a dictionary
    with open(dogfile, "r") as file:
        for line in file:
            dog_name = line.strip()
            dog_dic[dog_name] = 1

    # Check each image result
    for filename in results_dic:

        pet_label = results_dic[filename][0]
        classifier_label = results_dic[filename][1]

        pet_is_dog = 1 if pet_label in dog_dic else 0

        classifier_is_dog = 0
        for label in classifier_label.split(","):
            if label.strip() in dog_dic:
                classifier_is_dog = 1
                break

        results_dic[filename].extend([pet_is_dog, classifier_is_dog])