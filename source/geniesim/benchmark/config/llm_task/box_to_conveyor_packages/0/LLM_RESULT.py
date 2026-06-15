# Copyright (c) 2023-2026, AgiBot Inc. All Rights Reserved.
# Author: Genie Sim Team
# License: Mozilla Public License Version 2.0

from helper import *


@register()
def root_scene() -> Shape:
    """
    A warehouse parcel-sorting scene: express parcels start in a large package
    cart in front of the robot and the conveyor belt on the robot's right side is the
    placement target.
    """
    package_cart = transform_shape(
        library_call("usd", oid="benchmark_storage_bin_000", keywords=["source", "package_cart"]),
        translation_matrix((0.35, 0.86, 0.837)),
    )
    conveyor = transform_shape(
        library_call("usd", oid="benchmark_conveyor_belt_001", keywords=["target", "right_side", "conveyor_belt"]),
        translation_matrix((1.1, 0.86, 0.4280000030994414)),
    )
    parcel = transform_shape(
        library_call("usd", oid="bagged_clothing_01", keywords=["target_package", "soft_parcel", "bagged_clothing"]),
        translation_matrix((0.29, 0.78, 1.097)),
    )
    clutter_white = transform_shape(
        library_call("usd", oid="bagged_clothing_05", keywords=["distractor_package", "soft_parcel", "bagged_clothing"]),
        translation_matrix((0.48, 0.82, 1.087)),
    )
    clutter_red = transform_shape(
        library_call("usd", oid="bagged_clothing_08", keywords=["distractor_package", "soft_parcel", "bagged_clothing"]),
        translation_matrix((0.13, 0.86, 1.077)),
    )
    large_1 = transform_shape(
        library_call("usd", oid="bagged_clothing_12", keywords=["distractor_package", "soft_parcel", "bagged_clothing"]),
        translation_matrix((0.6, 0.96, 1.097)),
    )
    large_2 = transform_shape(
        library_call("usd", oid="bagged_clothing_20", keywords=["distractor_package", "soft_parcel", "bagged_clothing"]),
        translation_matrix((-0.01, 0.98, 1.107)),
    )
    small_label = transform_shape(
        library_call("usd", oid="benchmark_disposable_paper_cup_packaging_bag_000", keywords=["distractor_package", "packaging_bag"]),
        translation_matrix((0.19, 1.03, 1.147)),
    )
    side_left = transform_shape(
        library_call("usd", oid="benchmark_disposable_paper_cup_packaging_bag_001", keywords=["distractor_package", "packaging_bag", "side_left"]),
        translation_matrix((-0.11, 0.72, 1.087)),
    )
    side_right = transform_shape(
        library_call("usd", oid="bagged_clothing_15", keywords=["distractor_package", "soft_parcel", "bagged_clothing", "side_right"]),
        translation_matrix((0.69, 0.72, 1.087)),
    )
    soft_back = transform_shape(
        library_call("usd", oid="bagged_clothing_22", keywords=["distractor_package", "soft_parcel", "bagged_clothing", "back"]),
        translation_matrix((0.36, 1.08, 1.125)),
    )
    soft_front = transform_shape(
        library_call("usd", oid="bagged_clothing_25", keywords=["distractor_package", "soft_parcel", "bagged_clothing", "front"]),
        translation_matrix((0.34, 0.64, 1.105)),
    )
    soft_middle = transform_shape(
        library_call("usd", oid="bagged_clothing_28", keywords=["distractor_package", "soft_parcel", "bagged_clothing", "middle"]),
        translation_matrix((0.53, 1.08, 1.13)),
    )
    soft_left_top = transform_shape(
        library_call("usd", oid="bagged_clothing_03", keywords=["distractor_package", "soft_parcel", "bagged_clothing", "left_top"]),
        translation_matrix((0.08, 0.78, 1.14)),
    )
    return concat_shapes(
        package_cart,
        conveyor,
        parcel,
        clutter_white,
        clutter_red,
        large_1,
        large_2,
        small_label,
        side_left,
        side_right,
        soft_back,
        soft_front,
        soft_middle,
        soft_left_top,
    )
