rule Research_Demo_Fictional_Ransom_Note_String
{
    meta:
        description = "Toy example matching a fictional marker in a test file"
        author = "Student research demonstration"
        status = "illustrative_only"

    strings:
        $marker = "FICTIONAL_RESEARCH_MARKER_DO_NOT_USE_FOR_REAL_DETECTION"

    condition:
        $marker
}
