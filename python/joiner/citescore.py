"""Finds cite score based on conditions.
* fetched by `requests` module."""

import requests
import log
def by_issn(issn: str, date:str, eissn:str = None):
    """ 
    Args:
        issn (str): 1234-1234 or 12341234
        date (str): YYYY-MM-DD, e.g 2021-xx-xx only takes in year anyways
    """
    api_key = "f69f979012deb0b38a0f7e6907ac66f2" # 🟥 W.I.P needs to be randomized
    url = f"https://api.elsevier.com/content/serial/title?start=0&count=25&issn={issn}&view=CITESCORE"

    headers = {
        "X-ELS-APIKey": api_key
    }

    response = requests.get(url, headers=headers, timeout=10)
    data = response.json()
    
    try:
        entry = data['serial-metadata-response']['entry'][0]
    except:
        if eissn:
            url = f"https://api.elsevier.com/content/serial/title?start=0&count=25&issn={eissn}&view=CITESCORE"
            response = requests.get(url, headers=headers, timeout=10)
            data = response.json()
    
    try:
        entry = data['serial-metadata-response']['entry'][0]
        title = entry.get('dc:title')
        publisher = entry.get('dc:publisher')
        cite_score_data = entry.get('citeScoreYearInfoList', {})
    except Exception as e:
        #log.DEBUG(f'issn {issn} and eissn {eissn} not found')
        return None
    
    extracted_data = {
        "title": title,
        "publisher": publisher,
        "citeScoreYearInfo": cite_score_data.get('citeScoreYearInfo')
    }
    
    year_terbit = date[0:4]
    year_terbit_dict : dict = None
    for dic in extracted_data['citeScoreYearInfo']:
        if dic['@year'] == year_terbit:
            year_terbit_dict = dic
            break
    if year_terbit_dict: 
        extracted_data['citeScore_terbit'] = year_terbit_dict.get('citeScoreInformationList')[0].get('citeScoreInfo')[0].get('citeScore')
        extracted_data['percentile_terbit'] = max([int(x.get('percentile',0)) for x in year_terbit_dict.get('citeScoreInformationList')[0].get('citeScoreInfo')[0].get('citeScoreSubjectRank')])
        
    year_latest = extracted_data['citeScoreYearInfo'][0]['@year']
    if extracted_data['citeScoreYearInfo'][0]['@status'] == 'In-Progress':
        year_latest = str(int(year_latest)-1)
    year_latest_dict : dict = None
    for dic in extracted_data['citeScoreYearInfo']:
        if dic['@year'] == year_latest:
            year_latest_dict = dic
            break
    if year_latest_dict: 
        extracted_data['citeScore_current'] = year_latest_dict.get('citeScoreInformationList')[0].get('citeScoreInfo')[0].get('citeScore')
        extracted_data['percentile_current'] = max([int(x.get('percentile',0)) for x in year_latest_dict.get('citeScoreInformationList')[0].get('citeScoreInfo')[0].get('citeScoreSubjectRank')])

    try:
        return_citeScore_terbit = float(extracted_data['citeScore_terbit'])
        return_percentile_terbit = int(extracted_data['percentile_terbit'])
        return_citeScore_current = float(extracted_data['citeScore_current'])
        return_percentile_current = int(extracted_data['percentile_current'])
    except:
        return None

    return_dict = {'title': extracted_data.get('title'),
                    'publisher': extracted_data.get('publisher'),
                    'citeScore_terbit': return_citeScore_terbit,
                    'percentile_terbit': return_percentile_terbit,
                    'citeScore_current': return_citeScore_current,
                    'percentile_current': return_percentile_current,
                    'publisher': extracted_data.get('publisher')
                            }
    return return_dict

if __name__ == "__main__":
    def get_example():
        issn = '17426588'
        year = '2020-05-28'
        eissn = '17426596'
        print(by_issn(issn,year, eissn))
        
    #get_example()