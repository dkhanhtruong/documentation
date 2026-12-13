# pytorch dataset: Fashion-MNIST
import touchvision
MNIST_data = touchvision.datasets.name_dataset(
	roott = "",
	train = "",
	download ="")


# Use numpy saces data

# save dataset to float array
images = MNIST_data.numpy((astype(float))
# representative variable of dataset
target = MNIST_data.targets.numpy()

n = len(images)
print(f"Number of images: (n)") # 6 * 10^4
image.shape # ...

print(image[0]) # specific color pixel of first image

print(targets[0]) # label number


import plotly express as px

px.imshow(images[0], "import_color_mode")


sklearn.model_selection

import train_test_split

# cross fold validation


# Table as DataFrames

import pandas as pd

data = { name_col = value

df = pd.DataFrames(data) value_count()
df.head()
df.tail()
size()