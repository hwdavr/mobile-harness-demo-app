# Layer 4: Business Knowledge

Part of the [Notes App Design System](README.md). It says which pattern to use when, and what the pattern must do.
Appearance is in [visual rules](visual-rules.md) and [components](components.md). What each capability does is in
[`docs/product/requirements/`](../../docs/product/requirements/), which stays the source of truth for behavior.

## Choosing A Pattern

- Platform bottom sheets for action pickers and folder selectors, on `surface`.
- Confirm dialogs: two actions; the confirm action uses `error` when destructive.

## Item Options

Applies to the [item option sheets](components.md#item-option-sheets) for a note or folder.

- Rows appear in this order: Add to favorites (or Remove from favorites), Move to, Description (folders only),
  Rename, Archive.
- While a request is in flight, its row shows a progress arc in place of the icon, the other rows are dimmed and
  inactive, and the sheet cannot be dismissed.
- Rename and Description edit in the same sheet: a field filled with the current value (multi-line for Description)
  above Cancel and Save of equal weight with centered labels. Save is disabled until the value changes. A failure
  shows an `error` message under the field and changes Save to Retry.

### Action Failure Dialog

- A failed favorite or archive request shows a centered dialog over a scrim: title, message, and one OK button.

## Screen States

- The [State Messages](components.md#state-messages) layout applies to new and changed screens (approved by user,
  2026-12-24); other existing screens keep their approved layout until they are next redesigned.
