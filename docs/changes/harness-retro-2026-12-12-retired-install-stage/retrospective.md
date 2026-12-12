# Preserve the order of historical device-install receipts

The stop hook rejected the Home and Folders search review workspace because retiring
`Install App To Device` from the sliced-lane profile moved its historical US-1 row to
the end of the summary. Regenerating the tracked summary in place then failed the
slice check for uncommitted changes to a reviewed path.

Classification is **HARNESS_ENVIRONMENT**. A recorded device-install stage stays at
the end of its original slice. Slices without that receipt have no device-install
stage. This preserves the reviewed summary and lets new slices follow the current
profile without bringing back a retired stage.

The regression fixture covers both kinds of slice. The feature tracker and canonical
review workspace stay in place while the feature is awaiting review.
