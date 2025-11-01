import sys
import re
import json
import stanza

weps = {
    'Almost certain': {
        'phrases': [ 'almost certain', 'virtually certain', 'all but certain', 'highly probable', 'highly likely', 'odds overwhelming', 'chances overwhelming' ],
        'probability': 93,
        'uncertainty': 6
    },
    'Probable': {
        'phrases': [ 'probable', 'very likely', 'likely', 'we believe', 'we estimate' ],
        'probability': 75,
        'uncertainty': 12
    },
    'Even chance': {
        'phrases': [ '50–50', 'fifty-fifty', 'chances about even', 'chances a little better than even', 'chances a little less than even' ],
        'probability': 50,
        'uncertainty': 10
    },
    'Probably not': {
        'phrases': [ 'probably not', 'unlikely', 'improbable', 'we doubt', 'we don\'t believe', 'we do not believe', 'we don\'t estimate', 'we do not estimate', 'doubtful' ],
        'probability': 30,
        'uncertainty': 10
    },
    'Almost certainly not': {
        'phrases': [ 'almost certainly not', 'almost impossible', 'some slight chance', 'highly doubtful' ],
        'probability': 7,
        'uncertainty': 5
    },
    'Possible': {
        'phrases': [ 'could', 'may', 'might', 'perhaps', 'conceivable' ],
        'probability': None,
        'uncertainty': None
    }
}

phrase_to_label = {}
for label, info in weps.items():
    for phrase in info['phrases']:
        phrase_to_label[phrase.lower()] = label

def find_certainty_label( text, sentence_text=None ):
    text_lc = text.lower()
    
    # match phrases in the clause using word boundaries
    for phrase, label in phrase_to_label.items():
        if re.search( r'\b' + re.escape( phrase ) + r'\b', text_lc ):
            return label, phrase

    # check full sentence as a fallback
    if sentence_text:
        sentence_lc = sentence_text.lower()
        for phrase, label in phrase_to_label.items():
            if re.search( r'\b' + re.escape( phrase ) + r'\b', sentence_lc ):
                return label, phrase

    return 'Uncertain/Unknown', None

def get_probability_uncertainty( label ):
    info = weps.get(label)
    if not info: return None, None
    return info['probability'], info['uncertainty']

def create_pipeline( language='en' ):
    def build():
        return stanza.Pipeline(
            lang=language,
            processors='tokenize,mwt,pos,constituency',
            download_method=stanza.DownloadMethod.REUSE_RESOURCES,
            verbose=False
        )
    try:
        return build()
    except Exception:
        stanza.download( language )
        return build()

def extract_clauses( text, pipeline ):
    doc = pipeline( text )
    clauses = []

    for sentence in doc.sentences:
        sentence_text = sentence.text
        
        # check if any WEP phrase exists in the sentence
        sentence_lc = sentence_text.lower()
        matched = False

        for phrase in phrase_to_label.keys():
            if phrase in sentence_lc:
                matched = True
                break

        if matched:
            start = text.lower().find( sentence_lc )
            end = start + len( sentence_text )
            clauses.append(( sentence_text, start, end ))

    return clauses

def main():
    text = sys.stdin.read().strip()
    if not text:
        print( '[]' )
        return

    pipeline = create_pipeline()
    clauses = extract_clauses( text, pipeline )

    if not clauses:
        print( '[]' )
        return

    results = []

    for clause, start, end in clauses:
        label, _ = find_certainty_label( clause )
        prob, uncert = get_probability_uncertainty( label )
        results.append({
            'clause': clause,
            'index': start,
            'length': end - start,
            'certainty_label': label,
            'probability': prob,
            'uncertainty': uncert
        })

    print( json.dumps( results, ensure_ascii=False, indent=2 ) )

if __name__ == '__main__':
    main()
