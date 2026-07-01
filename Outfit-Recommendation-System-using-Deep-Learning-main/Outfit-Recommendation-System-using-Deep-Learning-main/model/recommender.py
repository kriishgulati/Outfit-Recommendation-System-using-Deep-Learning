
import pandas as pd
from surprise import Dataset, Reader, SVD

# sample dataset
data_dict = {
    "user_id":[1,1,1,2,2,3,3,3],
    "item_id":[101,102,103,101,104,102,103,105],
    "rating":[5,4,3,4,5,2,5,4]
}

df = pd.DataFrame(data_dict)

reader = Reader(rating_scale=(1,5))
data = Dataset.load_from_df(df[['user_id','item_id','rating']], reader)

trainset = data.build_full_trainset()
model = SVD()
model.fit(trainset)

all_items = df['item_id'].unique()

def get_recommendations(user_id):
    preds = []
    for item in all_items:
        pred = model.predict(user_id, item)
        preds.append((item, pred.est))
    preds.sort(key=lambda x: x[1], reverse=True)
    return [f"Item {i[0]}" for i in preds[:3]]
