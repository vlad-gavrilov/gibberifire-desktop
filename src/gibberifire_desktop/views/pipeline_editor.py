"""Pipeline editor UI for adding and configuring steps."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gibberifire.core.models import (
    BaseMethodParams,
    CombiningParams,
    EncodingParams,
    HomoglyphParams,
    ZWSPParams,
)
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from gibberifire_desktop.models.profile_builder import PARAMS_BY_METHOD

if TYPE_CHECKING:
    from gibberifire_desktop.models.profile_builder import PipelineStepDraft
    from gibberifire_desktop.presenters.base import PipelinePresenter


class PipelineEditor(QFrame):
    """Editable pipeline editor panel."""

    def __init__(self, templates: tuple[str, ...]) -> None:
        """Initialize the pipeline editor."""
        super().__init__()
        self._init_state(templates)
        self._build_layout()
        self._build_header()
        self._build_template_section()
        self._build_steps_section()
        self._build_param_section()
        self._build_status_section()
        self._bind_actions()

    def _init_state(self, templates: tuple[str, ...]) -> None:
        """Initialize non-UI state."""
        self._presenter: PipelinePresenter | None = None
        self._steps: list[PipelineStepDraft] = []
        self._profile_name = ''
        self._description = ''
        self._templates = templates

    def _build_layout(self) -> None:
        """Create the main layout."""
        self.setFrameShape(QFrame.StyledPanel)
        self._root = QVBoxLayout(self)
        self._root.setContentsMargins(12, 12, 12, 12)
        self._root.setSpacing(10)

    def _build_header(self) -> None:
        """Build the section header."""
        header = QLabel('Pipeline')
        section_flag = True
        header.setProperty('section', section_flag)
        self._root.addWidget(header)

    def _build_template_section(self) -> None:
        """Build template selector and description."""
        self._template_combo = QComboBox()
        self._template_combo.addItems(list(self._templates))
        self._template_combo.setProperty('role', 'field')
        self._reset_button = QPushButton('Reset')
        self._reset_button.setProperty('variant', 'secondary')
        self._description_label = QLabel('')
        self._description_label.setWordWrap(True)
        self._description_label.setProperty('role', 'field-help')

        template_group, template_layout = self._build_field_group('Template')
        template_row_container = QWidget()
        template_row = QHBoxLayout(template_row_container)
        template_row.setContentsMargins(6, 6, 6, 6)
        template_row.setSpacing(6)
        template_row.addWidget(self._template_combo)
        template_row.addWidget(self._reset_button)
        template_layout.addWidget(template_row_container)
        template_layout.addWidget(self._description_label)

        self._root.addWidget(template_group)

    def _build_steps_section(self) -> None:
        """Build step list and actions."""
        self._steps_list = QListWidget()
        self._steps_list.setSelectionMode(QAbstractItemView.SingleSelection)
        self._steps_list.setProperty('role', 'field')

        self._method_combo = QComboBox()
        self._method_combo.addItems(list(PARAMS_BY_METHOD.keys()))
        self._add_button = QPushButton('Add')
        self._add_button.setProperty('variant', 'secondary')
        method_row_container = QWidget()
        method_row = QHBoxLayout(method_row_container)
        method_row.setContentsMargins(6, 6, 6, 6)
        method_row.setSpacing(6)
        method_row.addWidget(self._method_combo)
        method_row.addWidget(self._add_button)

        self._duplicate_button = QPushButton('Duplicate')
        self._duplicate_button.setProperty('variant', 'secondary')
        self._remove_button = QPushButton('Remove')
        self._remove_button.setProperty('variant', 'secondary')
        self._move_up_button = QPushButton('Up')
        self._move_up_button.setProperty('variant', 'secondary')
        self._move_down_button = QPushButton('Down')
        self._move_down_button.setProperty('variant', 'secondary')
        buttons_row_container = QWidget()
        buttons_row = QHBoxLayout(buttons_row_container)
        buttons_row.setContentsMargins(6, 6, 6, 6)
        buttons_row.setSpacing(6)
        buttons_row.addWidget(self._duplicate_button)
        buttons_row.addWidget(self._remove_button)
        buttons_row.addWidget(self._move_up_button)
        buttons_row.addWidget(self._move_down_button)

        steps_group, steps_layout = self._build_field_group('Steps')
        steps_list_container = QWidget()
        steps_list_layout = QVBoxLayout(steps_list_container)
        steps_list_layout.setContentsMargins(6, 6, 6, 6)
        steps_list_layout.setSpacing(6)
        steps_list_layout.addWidget(self._steps_list)
        steps_layout.addWidget(steps_list_container)
        steps_layout.addWidget(method_row_container)
        steps_layout.addWidget(buttons_row_container)

        self._root.addWidget(steps_group)

    def _build_param_section(self) -> None:
        """Build parameter editor container."""
        self._param_form = QWidget()
        self._param_layout = QFormLayout(self._param_form)
        self._param_layout.setContentsMargins(0, 0, 0, 0)
        self._param_layout.setSpacing(6)
        self._param_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self._param_layout.setFormAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        self._param_layout.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        params_group, params_layout = self._build_field_group('Parameters')
        params_container = QWidget()
        params_container_layout = QVBoxLayout(params_container)
        params_container_layout.setContentsMargins(6, 6, 6, 6)
        params_container_layout.setSpacing(6)
        params_container_layout.addWidget(self._param_form)
        params_layout.addWidget(params_container)

        self._root.addWidget(params_group)

    def _build_status_section(self) -> None:
        """Build status line."""
        self._status_label = QLabel('')
        self._status_label.setProperty('status', 'neutral')
        self._root.addWidget(self._status_label)

    def _build_field_group(self, title: str) -> tuple[QFrame, QVBoxLayout]:
        """Create a labeled field group container."""
        group = QFrame()
        group.setProperty('role', 'field-group')
        layout = QVBoxLayout(group)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        label = QLabel(title)
        label.setProperty('role', 'field-label')
        layout.addWidget(label)
        return group, layout

    def _bind_actions(self) -> None:
        """Connect widget signals to handlers."""
        self._template_combo.currentTextChanged.connect(self._on_template_changed)
        self._reset_button.clicked.connect(self._on_reset_template)
        self._steps_list.currentRowChanged.connect(self._on_step_selected)
        self._add_button.clicked.connect(self._on_add)
        self._duplicate_button.clicked.connect(self._on_duplicate)
        self._remove_button.clicked.connect(self._on_remove)
        self._move_up_button.clicked.connect(self._on_move_up)
        self._move_down_button.clicked.connect(self._on_move_down)

    def set_presenter(self, presenter: PipelinePresenter) -> None:
        """Attach presenter after construction."""
        self._presenter = presenter

    def set_template_selection(self, name: str) -> None:
        """Select template without firing signal."""
        block_signals = True
        previous = self._template_combo.blockSignals(block_signals)
        self._template_combo.setCurrentText(name)
        self._template_combo.blockSignals(previous)

    def _on_template_changed(self, name: str) -> None:
        """Handle template selection changes."""
        if self._presenter is None:
            return
        self._presenter.load_template(name)

    def _on_reset_template(self) -> None:
        """Reset the pipeline to the selected template."""
        if self._presenter is None:
            return
        name = self._template_combo.currentText()
        if name:
            self._presenter.load_template(name)

    def _on_add(self) -> None:
        """Handle add button."""
        if self._presenter is None:
            return
        method = self._method_for_add()
        self._presenter.add_step(method)

    def _on_duplicate(self) -> None:
        """Handle duplicate button."""
        if self._presenter is None:
            return
        step = self._current_step()
        if step is None:
            return
        self._presenter.duplicate_step(step.step_id)

    def _on_remove(self) -> None:
        """Handle remove button."""
        if self._presenter is None:
            return
        step = self._current_step()
        if step is None:
            return
        self._presenter.remove_step(step.step_id)

    def _on_move_up(self) -> None:
        """Handle move up button."""
        if self._presenter is None:
            return
        step = self._current_step()
        if step is None:
            return
        self._presenter.move_step_up(step.step_id)

    def _on_move_down(self) -> None:
        """Handle move down button."""
        if self._presenter is None:
            return
        step = self._current_step()
        if step is None:
            return
        self._presenter.move_step_down(step.step_id)

    def _on_step_selected(self, index: int) -> None:
        """Handle step list selection."""
        if index < 0 or index >= len(self._steps):
            self._render_params(None)
            return
        self._render_params(self._steps[index])

    def _method_for_add(self) -> str:
        """Return a default method for new steps."""
        selected = self._method_combo.currentText()
        if selected:
            return selected
        options = list(PARAMS_BY_METHOD.keys())
        return options[0] if options else 'zwsp'

    def _current_step(self) -> PipelineStepDraft | None:
        """Return the currently selected step."""
        index = self._steps_list.currentRow()
        if index < 0 or index >= len(self._steps):
            return None
        return self._steps[index]

    def _render_params(self, step: PipelineStepDraft | None) -> None:
        """Render parameter editors for the selected step."""
        self._clear_param_layout()
        if step is None:
            return

        self._add_form_row('Method', QLabel(step.method))
        params = step.params
        self._add_seed_row(params)

        if isinstance(params, ZWSPParams):
            self._add_zwsp_rows(params)
            return
        if isinstance(params, (HomoglyphParams, CombiningParams)):
            self._add_probability_row(params)
            return
        if isinstance(params, EncodingParams):
            self._add_scheme_row(params)

    def _clear_param_layout(self) -> None:
        """Remove all widgets from the parameter layout."""
        while self._param_layout.count():
            item = self._param_layout.takeAt(0)
            if item is None:
                continue
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
            layout = item.layout()
            if layout is not None:
                while layout.count():
                    child = layout.takeAt(0)
                    if child.widget() is not None:
                        child.widget().deleteLater()
                layout.deleteLater()

    def _add_form_row(self, label: str, widget: QWidget) -> None:
        """Add a labeled row to the parameter form."""
        self._param_layout.addRow(QLabel(label), widget)

    def _add_seed_row(self, params: BaseMethodParams) -> None:
        """Add seed editor."""
        seed_box = QSpinBox()
        seed_box.setRange(-1, 2**31 - 1)
        seed_box.setSpecialValueText('Random')
        seed_value = -1 if params.seed is None else params.seed
        seed_box.setValue(seed_value)

        def _on_seed(value: int) -> None:
            params.seed = None if value < 0 else value

        seed_box.valueChanged.connect(_on_seed)
        self._add_form_row('Seed', seed_box)

    def _add_zwsp_rows(self, params: ZWSPParams) -> None:
        """Add ZWSP-specific controls."""
        self._add_burst_rows(params)
        self._add_initial_burst_rows(params)
        self._add_preserve_emoji_row(params)

    def _add_burst_rows(self, params: ZWSPParams) -> None:
        """Add min/max burst controls."""
        min_burst = QSpinBox()
        min_burst.setRange(0, 100)
        min_burst.setValue(params.min_burst)

        max_burst = QSpinBox()
        max_burst.setRange(1, 200)
        max_burst.setValue(params.max_burst)

        min_burst.setMaximum(max_burst.value())
        max_burst.setMinimum(max(1, min_burst.value()))

        def _on_min_burst(value: int) -> None:
            new_min = max(1, value)
            max_burst.setMinimum(new_min)
            if max_burst.value() < new_min:
                max_burst.setValue(new_min)
            params.min_burst = value

        def _on_max_burst(value: int) -> None:
            min_burst.setMaximum(value)
            if min_burst.value() > value:
                min_burst.setValue(value)
            params.max_burst = value

        min_burst.valueChanged.connect(_on_min_burst)
        max_burst.valueChanged.connect(_on_max_burst)
        self._add_form_row('Min burst', min_burst)
        self._add_form_row('Max burst', max_burst)

    def _add_initial_burst_rows(self, params: ZWSPParams) -> None:
        """Add initial burst controls."""
        use_initial_burst = QCheckBox()
        use_initial_burst.setChecked(params.use_initial_burst)
        self._add_form_row('Initial burst', use_initial_burst)

        initial_min = QSpinBox()
        initial_min.setRange(0, 200)
        initial_min.setValue(params.initial_burst_min)
        initial_max = QSpinBox()
        initial_max.setRange(1, 200)
        initial_max.setValue(params.initial_burst_max)
        initial_min.setEnabled(params.use_initial_burst)
        initial_max.setEnabled(params.use_initial_burst)

        initial_min.setMaximum(initial_max.value())
        initial_max.setMinimum(max(1, initial_min.value()))

        def _toggle_initial(checked: bool) -> None:  # noqa: FBT001
            params.use_initial_burst = checked
            initial_min.setEnabled(checked)
            initial_max.setEnabled(checked)

        use_initial_burst.toggled.connect(_toggle_initial)

        def _on_initial_min(value: int) -> None:
            new_min = max(1, value)
            initial_max.setMinimum(new_min)
            if initial_max.value() < new_min:
                initial_max.setValue(new_min)
            params.initial_burst_min = value

        def _on_initial_max(value: int) -> None:
            initial_min.setMaximum(value)
            if initial_min.value() > value:
                initial_min.setValue(value)
            params.initial_burst_max = value

        initial_min.valueChanged.connect(_on_initial_min)
        initial_max.valueChanged.connect(_on_initial_max)
        self._add_form_row('Initial min', initial_min)
        self._add_form_row('Initial max', initial_max)

    def _add_preserve_emoji_row(self, params: ZWSPParams) -> None:
        """Add preserve emoji toggle."""
        preserve_emoji = QCheckBox()
        preserve_emoji.setChecked(params.preserve_emoji)
        preserve_emoji.toggled.connect(lambda value: setattr(params, 'preserve_emoji', value))
        self._add_form_row('Preserve emoji', preserve_emoji)

    def _add_probability_row(self, params: HomoglyphParams | CombiningParams) -> None:
        """Add probability editor."""
        prob = QDoubleSpinBox()
        prob.setRange(0.0, 1.0)
        prob.setSingleStep(0.05)
        prob.setDecimals(2)
        prob.setValue(float(params.probability))
        prob.valueChanged.connect(lambda value: setattr(params, 'probability', value))
        self._add_form_row('Probability', prob)

    def _add_scheme_row(self, params: EncodingParams) -> None:
        """Add encoding scheme selector."""
        scheme = QComboBox()
        scheme.addItems(['hex', 'emoji'])
        scheme.setCurrentText(params.scheme)
        scheme.currentTextChanged.connect(lambda value: setattr(params, 'scheme', value))
        self._add_form_row('Scheme', scheme)

    # PipelineEditorView interface
    def get_profile_name(self) -> str:
        """Return the profile name."""
        return self._profile_name

    def get_profile_description(self) -> str:
        """Return the profile description."""
        return self._description

    def get_steps(self) -> list[PipelineStepDraft]:
        """Return pipeline steps."""
        return list(self._steps)

    def set_steps(self, steps: list[PipelineStepDraft]) -> None:
        """Replace pipeline steps."""
        self._set_status('', 'neutral')
        selected_step = self._current_step()
        selected_step_id = selected_step.step_id if selected_step else None
        self._steps = list(steps)
        self._steps_list.clear()
        selected_index = None
        for index, step in enumerate(steps):
            item = QListWidgetItem(step.method)
            self._steps_list.addItem(item)
            if selected_step_id and step.step_id == selected_step_id:
                selected_index = index
        if selected_index is not None:
            self._steps_list.setCurrentRow(selected_index)
        elif steps:
            self._steps_list.setCurrentRow(0)
        else:
            self._render_params(None)

    def set_profile_description(self, description: str) -> None:
        """Set profile description."""
        self._description = description
        self._description_label.setText(description)

    def set_profile_name(self, name: str) -> None:
        """Set profile name."""
        self._profile_name = name

    def show_error(self, message: str) -> None:
        """Show error message."""
        self._set_status(message, 'error')

    def _set_status(self, message: str, status: str) -> None:
        """Update status label text and style."""
        self._status_label.setText(message)
        self._status_label.setProperty('status', status)
        self._status_label.style().unpolish(self._status_label)
        self._status_label.style().polish(self._status_label)
