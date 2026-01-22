#!/usr/bin/env python
# -*- coding: UTF-8 -*-

from see.models.esl import ESLBackBone


def get_model(config):
    if config.NAME == "eSL":
        return ESLBackBone(
            input_frames=config.input_frames,
            event_moments=config.event_moments,
            hidden_channels=config.hidden_channels,
            high_dim_channels=config.high_dim_channels,
            loop=config.loop,
        )
    else:
        raise ValueError(f"Unknown model: {config.NAME}. Only 'eSL' is supported in this version.")
