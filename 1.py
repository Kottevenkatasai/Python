def lostFragments(sent, received):
    sent_words = sent.split()
    received_words = set(received.split())
    missing_words = []
    for word in sent_words:
        if word not in received_words:
            missing_words.append(word)
    return missing_words