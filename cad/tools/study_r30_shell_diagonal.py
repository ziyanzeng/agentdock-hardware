"""Run the same shell slice and checks with the rear-right part rotated in XY."""
from pathlib import Path
import check_r30_shell_print as check
import study_r30_shell_print as study

OUT = Path(__file__).resolve().parents[1] / 'assemblies/R30-serviceable/manufacturing/P03-shell-diagonal'


if __name__ == '__main__':
    study.OUT = OUT
    study.main()
    check.OUT = OUT
    check.main()
