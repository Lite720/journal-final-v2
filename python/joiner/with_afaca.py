"""Stands for: Authors, First Author, Corresponding Author
* Cleans existing Authors and figuring out the first author and corresponding author
as well as UNSRI affiliations.
"""
from global_variables import global_var

def fill(previous_dict):
    """Stores new stuff to previous dict"""
    
    # hint: authors and author affils is not usually null,
    # however, correspondance can be null.
    # authors and author affils have the same index.
    
    raw_authors = previous_dict.get('authors')
    raw_authors_affils = previous_dict.get('authors_affils')
    raw_correspondance = previous_dict.get('correspondance')
    unsri_check_list = ['Universitas Sriwijaya', "University of Sriwijaya", "Sriwijaya University"]
    
    if not raw_authors:
        return previous_dict
    
    ### ------------- FACA ------------- ###
    
    raw_authors_list = raw_authors.split(';')
    raw_authors_affils_list = raw_authors_affils.split(';')

    first_author = raw_authors_list[0]
    first_author_affils = raw_authors_affils_list[0]
        
    is_fa = False
    is_fa_unsri = False
    is_ca = False
    is_ca_unsri = False

    if str(global_var.scopusID) in first_author:
        is_fa = True

    if any(substring in first_author_affils for substring in unsri_check_list):
        is_fa_unsri = True
        
    i_found = 0
    for i, names in enumerate(raw_authors_list):
        if str(global_var.scopusID) in names:
            i_found = i
            break
    
    found_name_affils = raw_authors_affils_list[i_found]
    found_corr_name = found_name_affils.split(' ')
    if found_corr_name[0] == '': found_corr_name.pop(0)
    found_name = f'{found_corr_name[1]} {found_corr_name[0]}'
    found_name = found_name.strip()
    found_name = found_name.replace(',','')

    if raw_correspondance:
        
        corerespondance_list = raw_correspondance.split(';')
        if corerespondance_list[0] == '': corerespondance_list.pop(0)
        if found_name in corerespondance_list[0]:
            is_ca = True
        if any(substring in raw_correspondance for substring in unsri_check_list):
            is_ca_unsri = True
        
    previous_dict['signature'].append('afaca')
    previous_dict['is_fa'] = is_fa
    previous_dict['is_fa_unsri'] = is_fa_unsri
    previous_dict['is_ca'] = is_ca
    previous_dict['is_ca_unsri'] = is_ca_unsri
    
    
    ### ------------- AUTHORS ------------- ###
    
    names = raw_authors
    names = names.replace('(','')
    names = names.replace(')','')
    names = ''.join([i for i in names if not i.isdigit()])
    names_list = names.split(';')

    new_names_list = []
    for name in names_list:
        name_sep = name.split(',')
        if len(name_sep) == 2:
            temp_ = name_sep[1].strip()
            name_sep[1] = name_sep[0].strip()
            name_sep[0] = temp_
            name = ' '.join(name_sep)
        else:
            name = name.strip()
        new_names_list.append(name)
    new_authors = ', '.join(new_names_list)
    
    previous_dict['authors_old'] = previous_dict['authors']
    previous_dict['authors'] = new_authors
    
    return previous_dict