#!/usr/bin/env python
# -*- coding: UTF-8 -*-

from see.datasets.see_dataset import get_see_everything_everytime_with_event_dataset_all


def get_dataset(config):
    if config.NAME == "see_everything_everytime_dataset":
        return get_see_everything_everytime_with_event_dataset_all(
            root=config.root,
            in_frames=config.in_frames,
            crop_h=config.crop_h,
            crop_w=config.crop_w,
            ev_rep_cfg=config.event_representation_config,
            testing_mapping_type=config.testing_mapping_type,
            training_mapping_type=config.training_mapping_type,
            sample_step=config.sample_step,
        )
    else:
        raise ValueError(f"Unknown dataset: {config.NAME}. Only 'see_everything_everytime_dataset' is supported in this version.")
