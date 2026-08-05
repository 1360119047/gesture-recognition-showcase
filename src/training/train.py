from sklearn import svm
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif
import pandas as pd
import joblib

def convert_string_to_list(string):
    # Check if the string contains multiple lists
    if '[' in string:
        # Replace '[' and ']' with empty strings and split the remaining string
        values = string.replace('[', '').replace(']', '').split(',')
        # Convert each value to a float
        return_list =  [float(value) for value in values]
        return return_list
    else:
        # Convert the single list string to an actual list of floats
        return [float(x) for x in string.strip('[]').split(',')]

# Load your training dataset
train_dataset_path = 'test_dataset.csv'  # Update with your actual path
train_dataset = pd.read_csv(train_dataset_path)

# Load your testing dataset
test_dataset_path = 'test_dataset.csv'  # Update with your actual path
test_dataset = pd.read_csv(test_dataset_path)

# Extract features (X) and labels (y) from the training dataset
exclude_columns = ['ID', 'label', 'audio0', 'audio2', 'audio2_mfcc', 'name']
features_columns = [col for col in train_dataset.columns if col not in exclude_columns]

# Convert string representations of lists to actual lists for all relevant columns
for col in features_columns:
    if train_dataset[col].dtype == 'O':
        train_dataset[col] = train_dataset[col].apply(convert_string_to_list)

# Ensure there are no NaN values
# train_dataset = train_dataset.dropna()

# print(train_dataset.columns)
# print(features_columns)

# # Double-check the number of features
# if len(features_columns) == len(train_dataset[features_columns]):
#     X_train = train_dataset[features_columns].values.tolist()
# else:
#     print("Number of features doesn't match!")

print(train_dataset['Angle_Y'].values.tolist())
# with open("Angle_Y.txt", 'w') as file:
#     mfcc_list = train_dataset['Angle_Y'].values.tolist()

#     # Convert the list to a string with elements separated by a comma
#     mfcc_string = ','.join(map(str, mfcc_list))
#     file.write(mfcc_string) 

X_train = train_dataset[features_columns].values.tolist()
y_train = train_dataset['label']


# Extract features (X) and labels (y) from the testing dataset
for col in features_columns:
    if test_dataset[col].dtype == 'O':
        test_dataset[col] = test_dataset[col].apply(convert_string_to_list)

# Ensure there are no NaN values
test_dataset = test_dataset.dropna()

X_test = test_dataset[features_columns].values.tolist()
y_test = test_dataset['label']

# Feature Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Feature Selection (example: using ANOVA F-statistic)
k_best = SelectKBest(f_classif, k='all')
X_train = k_best.fit_transform(X_train, y_train)
X_test = k_best.transform(X_test)

# Initialize the SVM model
svm_model = svm.SVC()

# Train the SVM model
svm_model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = svm_model.predict(X_test)

# Calculate accuracy on the test set
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy on the test set: {accuracy}")

# Save the trained SVM model to a file
joblib.dump(svm_model, 'svm_model.joblib')
