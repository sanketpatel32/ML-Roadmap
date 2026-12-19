"""Compare two classifiers on the same held-out Iris flowers."""

from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def main():
    iris = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.2, stratify=iris.target, random_state=42
    )
    baseline = DummyClassifier(strategy="most_frequent")
    tree = DecisionTreeClassifier(max_depth=2, random_state=42)
    baseline.fit(x_train, y_train)
    tree.fit(x_train, y_train)

    predictions = tree.predict(x_test)
    print(f"Test flowers: {len(y_test)}")
    print(f"Baseline accuracy: {accuracy_score(y_test, baseline.predict(x_test)):.1%}")
    print(f"Tree accuracy: {accuracy_score(y_test, predictions):.1%}")
    print("Rows = actual, columns = predicted")
    print("Order:", ", ".join(iris.target_names))
    print(confusion_matrix(y_test, predictions))


if __name__ == "__main__":
    main()
