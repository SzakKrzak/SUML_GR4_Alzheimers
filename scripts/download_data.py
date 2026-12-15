import requests, zipfile, io

r = requests.get('https://www.kaggle.com/api/v1/datasets/download/rabieelkharoua/alzheimers-disease-dataset')

z = zipfile.ZipFile(io.BytesIO(r.content))
z.extractall("data")