# Home Tab — delta

## MODIFIED Requirements

### Requirement: FR-003 Search displayed notes
The app SHALL filter the selected Home list by note title or full note body, ignoring case.

#### Scenario: AC-005 Matching search
- **WHEN** the user enters a search query matching a note's title or body text in the selected Home filter
- **THEN** the matching note remains in the list, including when the match lies beyond the card's preview excerpt.

#### Scenario: AC-041 Several words
- **WHEN** the query has several words
- **THEN** a note matches only when every word appears in its title or body, in any order, including as part of a longer word.

#### Scenario: AC-042 Case and accents
- **WHEN** the query differs from a note's text only in letter case or accents
- **THEN** the note matches, so "cafe" finds "Café" and "café" finds "cafe".

#### Scenario: AC-043 Result order
- **WHEN** a search shows matching notes
- **THEN** they keep the order they have in the selected filter's list.

#### Scenario: AC-006 No search matches
- **WHEN** the search finds no notes in the selected Home filter
- **THEN** Home displays the search empty state.

## ADDED Requirements

### Requirement: FR-015 Search field behavior on Home
The app SHALL update the Home list as the user changes the search query, without a submit action.

#### Scenario: AC-036 Live filtering
- **WHEN** the user types or deletes text in the Home search field
- **THEN** the list of the selected filter updates to the matching notes without any further action.

#### Scenario: AC-037 Blank query
- **WHEN** the search field is empty or contains only spaces
- **THEN** Home shows the full list of the selected filter.

#### Scenario: AC-038 Query kept across filter changes
- **GIVEN** the user has entered a query
- **WHEN** the user selects another Home filter
- **THEN** the query stays in the field and the new filter's list shows only its notes that match the query.

#### Scenario: AC-039 Search while loading or failed
- **GIVEN** Home is loading or shows the shared failure state
- **WHEN** the user has entered a query
- **THEN** the search field stays available, and when the content loads the list shows the notes that match the query.
- **AND** the shared failure keeps its single Retry, as in AC-015 and AC-019.

#### Scenario: AC-040 Session change clears search
- **WHEN** the active session ends or changes
- **THEN** the query is cleared and no result from the prior account appears.
