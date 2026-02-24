from django.shortcuts import render

# Create your views here.
def unique_numbers(req):
    # list with duplicates
    numbers_list = [1,2,3,4,5,6,7,8,9,10]

    # convert list to set (remove duplicates)
    unique_set = set(numbers_list)
    unique_numbers = list(unique_set)
    return render(req, 'unique.html', {
        'numbers':numbers_list,
        'unique_numbers': unique_numbers
    })

def unique_subjects(request):
    # List with duplicates
    subjects = ['Math', 'Science', 'Math', 'English', 'Science', 'Computer']

    # Remove duplicates using Set
    unique_subjects = list(set(subjects))

    return render(request, 'subjects.html', {
        'subjects': unique_subjects
    })