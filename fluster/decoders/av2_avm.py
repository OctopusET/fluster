# Fluster - testing framework for decoders conformance
# Copyright (C) 2026, Collabora Ltd.
#  Author: Sungjoon Moon <sungjoon.moon@collabora.com>
#
# This library is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public License
# as published by the Free Software Foundation; either version 3
# of the License, or (at your option) any later version.
#
# This library is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this library. If not, see <https://www.gnu.org/licenses/>.
from typing import Any, Dict, Optional

from fluster.codec import Codec, OutputFormat
from fluster.decoder import Decoder, register_decoder
from fluster.utils import file_checksum, run_command


@register_decoder
class AV2AVMDecoder(Decoder):
    """libavm AV2 reference decoder implementation"""

    name = "libavm-AV2"
    description = "libavm AV2 reference decoder"
    binary = "avmdec"
    codec = Codec.AV2
    is_reference = True

    def decode(
        self,
        input_filepath: str,
        output_filepath: str,
        output_format: OutputFormat,
        timeout: int,
        verbose: bool,
        keep_files: bool,
        optional_params: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Decodes input_filepath in output_filepath"""
        cmd = [
            self.binary,
            "--rawvideo",
            input_filepath,
            "-o",
            output_filepath,
        ]
        run_command(cmd, timeout=timeout, verbose=verbose)
        return file_checksum(output_filepath)
