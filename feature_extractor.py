# feature_extractor.py
# This file converts raw CSV data into model features


def extract_logon_features(row):
    return [[
        row['user_enc'],
        row['pc_enc'],
        row['hour']
    ]]

def extract_file_features(row):
    return [[
        row['user_enc'],
        row['file_enc'],
        row['pc_enc'],
        row['content_size'],
        row['hour'],
        row['is_night']
    ]]


def extract_email_features(row):
    return [[
        row['user_enc'],
        row['pc_enc'],
        row['to_enc'],
        row['size'],
        row['content_length'],
        row['has_attachment'],
        row['hour'],
        row['is_night']
    ]]
