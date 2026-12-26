import unittest
from scripts.suggest_geonames_lgd_fuzzy_review import build
class FuzzyReviewTests(unittest.TestCase):
 def test_exact_candidate_preserved_and_fuzzy_never_assigned(self):
  groups=[{'admin1_name':'State A','admin2_code':'1','admin2_name':'Alpha District','record_count':'2'},{'admin1_name':'State A','admin2_code':'2','admin2_name':'Alphaa','record_count':'3'}]
  districts=[{'state_name':'State A','district_name':'Alpha','lgd_district_code':10}]
  exact=[{'admin1_name':'State A','admin2_code':'1','candidate_status':'EXACT_NAME_AND_STATE_UNIQUE_CANDIDATE_NOT_ASSIGNED','candidate_lgd_district_code':'10','candidate_district_name':'Alpha','candidate_state_name':'State A'}]
  rows,counts=build(groups,districts,exact)
  self.assertEqual(rows[0]['review_status'],'EXACT_CANDIDATE_NOT_ASSIGNED')
  self.assertEqual(rows[1]['review_status'],'FUZZY_CANDIDATE_NOT_ASSIGNED')
  self.assertEqual(rows[1]['candidate_lgd_district_code'],'10')
  self.assertEqual(counts['exact_unique_candidates_preserved'],1)
 def test_state_must_match(self):
  rows,_=build([{'admin1_name':'Other State','admin2_code':'1','admin2_name':'Alpha','record_count':'1'}],[{'state_name':'State A','district_name':'Alpha','lgd_district_code':10}],[])
  self.assertEqual(rows[0]['review_status'],'NO_RELIABLE_FUZZY_CANDIDATE')
  self.assertEqual(rows[0]['candidate_lgd_district_code'],'')
if __name__=='__main__':unittest.main()
