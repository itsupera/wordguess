import torch
from transformers import AutoTokenizer, AutoModelForMaskedLM

model_name = "cl-tohoku/bert-base-japanese-v2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForMaskedLM.from_pretrained(model_name)

# prepare input
# input_ids = tokenizer.encode(f"{tokenizer.mask_token}が家で食べるの？。", return_tensors="pt")
input_ids = tokenizer.encode(f"劣等感は 、 自分が他人に{tokenizer.mask_token}ていると感じること。", return_tensors="pt")
# "劣等感は 、 自分が他人に劣っていると感じること。"
masked_index = torch.where(input_ids == tokenizer.mask_token_id)[1][0].tolist()
result = model(input_ids)
pred_ids = result[0][:, masked_index].topk(50).indices.tolist()[0]
for pred_id in pred_ids:
    output_ids = input_ids.tolist()[0]
    output_ids[masked_index] = pred_id
    print(tokenizer.decode(output_ids))



# with open("jpn_sentences.tsv", "r") as f:
#     for line in f:
#         columns = line.split("\t")
#         sentence = columns[2]