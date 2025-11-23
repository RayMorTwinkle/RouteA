"""
变异操作模块
包含交换变异、倒置变异、扰乱变异等方法
"""

from .base_mutation import MutationOperator
from .swap_mutation import SwapMutation
from .inversion_mutation import InversionMutation
from .scramble_mutation import ScrambleMutation

__all__ = ['MutationOperator', 'SwapMutation', 'InversionMutation', 'ScrambleMutation']