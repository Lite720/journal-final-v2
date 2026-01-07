"""Creates categorization and fills previous_dict
JKI stands for jenis karya ilmiah. A categorization of works based on a few parameters, the
categorizations include:
1. Artikel Ilmiah pada Jurnal Bereputasi
2. Artikel Ilmiah pada Jurnal Terkakreditasi Nasional RISTEK-BRIN
3. Prosiding Seminar / Konferensi Internasional Bereputasi
4. Prosiding Seminar / Konferensi Internasional
5. Prosiding Seminar Nasional
6. Lainnya
"""
from langdetect import detect_langs
import time 
import log
def fill(previous_dict):
    """Fills previous_dict with jki categorization"""
    previous_dict['signature'].append('jki')
    
    curr_type = previous_dict.get('type')
    curr_title = previous_dict.get('title')
    curr_signature = previous_dict.get('signature')
    curr_language = "en"
    
    for retry in range(3):
        try:
            language_list = detect_langs(curr_title)
            if language_list[0].lang == "id":
                curr_language = "id"
            break
        except Exception as e:
            log.DEBUG(f"Error in language detection {e}")
            time.sleep(2) 
    
    if curr_type == "Conference Paper":
        if "citescore" in curr_signature:
            previous_dict['jenis_karya_ilmiah'] = 3
            return previous_dict # Prosiding Seminar / Konferensi Internasional Bereputasi
        else:
            if curr_language == "en":
                previous_dict['jenis_karya_ilmiah'] = 4
                return previous_dict # Prosiding Seminar / Konferensi Internasional
            if curr_language == "id":
                previous_dict['jenis_karya_ilmiah'] = 5
                return previous_dict # Prosiding Seminar Nasional
            previous_dict['jenis_karya_ilmiah'] = 6
            return previous_dict # No category
    
    if curr_type == 'Article':
        if ("j_id" in curr_signature) and not ("citescore" in curr_signature): 
            previous_dict['jenis_karya_ilmiah'] = 2
            return previous_dict # Artikel Ilmiah pada Jurnal Terkakreditasi Nasional RISTEK-BRIN
        if "citescore" in curr_signature: 
            previous_dict['jenis_karya_ilmiah'] = 1
            return previous_dict # Artikel Ilmiah pada Jurnal Bereputasi
        previous_dict['jenis_karya_ilmiah'] = 6
        return previous_dict # No category
    else:
        """
        This case will not happen without scholar scrape.
        
        if findStringinString.find(['jurnal','journal','artikel','article'],res.get('publicationName'), v= True):
            if j_id: return 2 # Artikel Ilmiah pada Jurnal Terkakreditasi Nasional RISTEK-BRIN
        if findStringinString.find(['jurnal','journal','artikel','article'],res.get('judul'), v= True):
            if j_id: return 2 # Artikel Ilmiah pada Jurnal Terkakreditasi Nasional RISTEK-BRIN
        """
    previous_dict['jenis_karya_ilmiah'] = 6
    return previous_dict # No category
