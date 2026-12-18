# Candidate jscpd findings — Android US-1

Unapproved candidates only; no exception is activated. These are detector fragments, not proposed suppressions. A structural rewrite of the toolbar into parallel arrays retained six findings and was reverted because it weakened the row associations.

## java/com/example/notesapp/data/notes/repository/DefaultCollectionsRepository.kt:16-29 ↔ java/com/example/notesapp/data/notes/repository/DefaultItemActionsRepository.kt:18-30

Imports, framework injection and distinct repository constants; extracting these declarations would couple separate repositories.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
import com.example.notesapp.domain.notes.repository.CollectionsRepository
import com.squareup.moshi.JsonDataException
import java.io.IOException
import javax.inject.Inject
import javax.inject.Provider
import javax.inject.Singleton
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import retrofit2.HttpException

private const val TAG = "NotesApp/Collections"
private const val HTTP_UNAUTHORIZED = 401

// One request per call, authorized with the session's token; a 401 renews the session and replays it once.
```

## java/com/example/notesapp/ui/editor/screen/EditorScreen.kt:76-82 ↔ java/com/example/notesapp/ui/tabs/screen/MainTabsScreen.kt:42-50

Import sequences and a composable declaration are normalized to the same tokens; the two declarations have distinct responsibilities.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
import com.example.notesapp.ui.editor.viewmodel.EditorViewModel
import com.example.notesapp.ui.tabs.screen.AppIcon
import com.example.notesapp.ui.tabs.screen.isKeyboardShown
import com.example.notesapp.ui.theme.AppColors

@Composable
fun EditorScreen(viewModel: EditorViewModel, onBack: () -> Unit) {
```

## java/com/example/notesapp/ui/editor/screen/EditorScreen.kt:238-245 ↔ java/com/example/notesapp/ui/editor/screen/EditorScreen.kt:239-246

Overlapping entries of the same ordered toolbar list; extracting a shared function would obscure distinct icons, labels and identifiers.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
        add(Triple(Icons.Outlined.Add, R.string.editor_tool_add, "editor_tool_add"))
        add(Triple(Icons.Outlined.FormatSize, R.string.editor_tool_format, "editor_tool_format"))
        add(Triple(Icons.Outlined.Checklist, R.string.editor_tool_checklist, "editor_tool_checklist"))
        add(Triple(Icons.Outlined.Link, R.string.editor_link_description, "editor_tool_link"))
        add(Triple(Icons.Outlined.AlternateEmail, R.string.editor_mention_description, "editor_tool_mention"))
        add(Triple(Icons.Outlined.ChatBubbleOutline, R.string.editor_add_comment_action, "editor_tool_comment"))
        add(Triple(Icons.Outlined.Mood, R.string.editor_emoticon_description, "editor_tool_smile"))
        add(Triple(Icons.Outlined.Undo, R.string.editor_undo_description, "editor_tool_undo"))
```

## java/com/example/notesapp/ui/editor/screen/EditorScreen.kt:268-274 ↔ java/com/example/notesapp/ui/editor/screen/EditorScreen.kt:269-275

Overlapping entries of the same ordered menu list; each row has its own resource, identifier and icon.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
        Triple(R.string.folders_sheet_add_to_favorites, "editor_more_favorite", Icons.Outlined.StarBorder),
        Triple(R.string.editor_share_action, "editor_more_share", Icons.Outlined.Share),
        Triple(R.string.editor_add_comment_action, "editor_more_comment", Icons.Outlined.AddComment),
        Triple(R.string.editor_view_comments, "editor_more_comments", Icons.Outlined.Forum),
        Triple(R.string.folders_move_to_action, "editor_more_move", Icons.Outlined.DriveFileMove),
        Triple(R.string.folders_rename_action, "editor_more_rename", Icons.Outlined.Edit),
        Triple(R.string.editor_export_action, "editor_more_export", Icons.Outlined.Download),
```

## java/com/example/notesapp/ui/items/screen/ItemActions.kt:550-555 ↔ java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt:212-221

Different buttons with different dimensions, color, labels and actions; a common abstraction needs a design contract and risks changing appearance.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
                modifier = Modifier.heightIn(min = 40.dp).testTag("item_action_failed_ok"),
                shape = RoundedCornerShape(14.dp),
                colors = ButtonDefaults.buttonColors(containerColor = AppColors.Gray)
            ) { Text(stringResource(R.string.item_action_failed_ok), color = AppColors.Text, fontSize = 14.sp) }
        }
    )
```

## java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt:72-79 ↔ java/com/example/notesapp/ui/tabs/screen/MainTabsScreen.kt:50-57

Distinct public screen parameters normalized by name; grouping requires changing call sites and API shape without reducing actual behavior duplication.

Normalized match as reported (renamed identifiers are treated as equivalent):
```kotlin
    parentPadding: PaddingValues,
    state: HomeUiState = HomeUiState.Idle,
    onRetry: () -> Unit = {},
    onSelectFolder: (String?) -> Unit = {},
    onOpenNoteOptions: (String) -> Unit = {},
    onOpenNote: (String) -> Unit = {},
    onNewNote: () -> Unit = {},
    modifier: Modifier = Modifier,
```
