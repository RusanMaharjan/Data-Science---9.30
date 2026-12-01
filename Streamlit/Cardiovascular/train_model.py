from app.models import logistic, svm

if __name__ == '__main__':
    logistic()
    print('Logistic Model and Scaler converted...')
    svm()
    print('SVM Model and Scaler converted...')