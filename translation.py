from transformers import AutoModelForSeq2SeqLM, AutoTokenizer 

model_name = "facebook/nllb-200-distilled-600M"
tokenizer = AutoTokenizer.from_pretrained(model_name) 
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

LANG_CODE_MAP = {
    "hi": "hin_Deva",   # Hindi
    "te": "tel_Telu",   # Telugu
}

def translate_text(text, target_lang):
    if target_lang not in LANG_CODE_MAP:
        raise ValueError(f"Unsupported target language: {target_lang}")
    
    tgt_lang_code = LANG_CODE_MAP[target_lang]
    tokenizer.src_lang = "eng_Latn"
    
    encoded = tokenizer(text, return_tensors="pt")
    generated_tokens = model.generate(
        **encoded,
        forced_bos_token_id=tokenizer.convert_tokens_to_ids(tgt_lang_code) # ✅ This is the corrected line
    )
    
    return tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]