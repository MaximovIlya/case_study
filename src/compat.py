

import torch


if not getattr(torch.load, '_supar_compat', False):
    _orig_torch_load = torch.load

    def _torch_load_compat(f, *args, **kwargs):
        kwargs.setdefault('weights_only', False)
        return _orig_torch_load(f, *args, **kwargs)

    _torch_load_compat._supar_compat = True
    torch.load = _torch_load_compat
