#-------------------------------------------------------------------------
# AUTHOR: Thuy An Nguyen
# FILENAME: decision_tree.py
# SPECIFICATION: This program builds and visualizes a depth-2 decision tree for contact lens prescription.
# FOR: CS 4210- Assignment #1
# TIME SPENT: 3 days
#-----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

#reading the data in a csv file
with open('contact_lens.csv', 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         db.append (row)

#encode the original categorical training features into numbers and add to the 4D array X.
#--> add your Python code here
for row in db:
    # Age: Young=1, Prepresbyopic=2, Presbyopic=3
    age = 1 if row[0] == 'Young' else 2 if row[0] == 'Prepresbyopic' else 3
    
    # Spectacle: Myope=1, Hypermetrope=2
    spectacle = 1 if row[1] == 'Myope' else 2
    
    # Astigmatism: No=1, Yes=2
    astigmatism = 1 if row[2] == 'No' else 2
    
    # Tear: Reduced=1, Normal=2
    tear = 1 if row[3] == 'Reduced' else 2
    
    X.append([age, spectacle, astigmatism, tear])

#encode the original categorical training classes into numbers and add to the vector Y.
#--> addd your Python code here
for row in db:
    # Class: Yes=1, No=0
    class_value = 1 if row[4] == 'Yes' else 0
    Y.append(class_value)

#fitting the depth-2 decision tree to the data using entropy as your impurity measure
#--> addd your Python code here
clf = tree.DecisionTreeClassifier(criterion='entropy', max_depth=2)
clf = clf.fit(X, Y)

#plotting decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'], class_names=['Yes','No'], filled=True, rounded=True)
plt.show()