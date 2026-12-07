package educational.evidence
import rego.v1

# Generic evidence gate, NOT an implementation of any legal provision.
default outcome := "ABSTAIN_INCOMPLETE"
outcome := "ABSTAIN_UNTRUSTED_PROVENANCE" if {
    input.trusted == false
}
outcome := "REVIEW_CONTRADICTION" if {
    input.trusted == true
    input.contradictory == true
}
outcome := "REVIEW_STALE" if {
    input.trusted == true
    input.contradictory == false
    input.stale == true
}
outcome := "READY_FOR_HUMAN_REVIEW" if {
    input.trusted == true
    input.contradictory == false
    input.stale == false
    input.complete == true
}
